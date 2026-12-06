#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-three
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; g++ --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || rc=$?
    echo "$rc" > "evidence/$name.exit.txt"
    cat "evidence/$name.stderr" >&2
    return "$rc"
}
if [[ "$PART" == packing ]]; then
    mkdir -p evidence/catalogs
    record build g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$dir/rank_catalog.cpp" -o /tmp/bd-ranks
    record small python -B "$dir/check_catalog.py" --generator /tmp/bd-ranks
    for type in 441 442 443 444 433 432 431 422; do
        record "rank-$type" /tmp/bd-ranks "$type" 1 "evidence/catalogs/$type.tsv"
    done
    record packing python -B "$dir/pack_catalog.py" --profiles "$dir/remaining.txt" --catalog-dir evidence/catalogs --out evidence/packing.jsonl --nodes 1200 --rank-reference 07-EXTREMAL/results/issue14/evidence/9076592690f6d01f7aa3c7e8852c0a6ae6de60c8/ranks
    cat evidence/packing.stdout
else
    record build g++ -std=c++17 -O3 07-EXTREMAL/results/issue16/endpoint_search.cpp -o /tmp/bd-domain
    record build-gap g++ -std=c++17 -O3 "$dir/gap_search.cpp" -o /tmp/bd-gap
    record partition awk -v "p=$PART" '(NR-1)%12==p' "$dir/remaining.txt"
    record bounded python -B "$dir/q9_search.py" --solver /tmp/bd-domain --cores evidence/partition.stdout --out evidence/search --budget 120000000 --probe-count 16 --plain-count 0
    record unresolved python -c 'import json; print("\n".join(r["profile"] for r in map(json.loads,open("evidence/search/coverage.jsonl")) if r["status"]=="UNKNOWN"))'
    record gaps python -B "$dir/q9_search.py" --solver /tmp/bd-gap --cores evidence/unresolved.stdout --out evidence/gaps --budget 180000000 --probe-count 0 --plain-count 0
    record k4subset awk -v "p=$PART" '(NR-1)%12==p' "$dir/necessary84.txt"
    record four-search python -B "$dir/q9_search.py" --solver /tmp/bd-domain --cores evidence/k4subset.stdout --out evidence/four --budget 8000000 --probe-count 0 --plain-count 0
    cat evidence/bounded.stdout evidence/gaps.stdout evidence/four-search.stdout
fi
