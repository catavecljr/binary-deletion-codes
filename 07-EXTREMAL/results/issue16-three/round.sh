#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-three
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "${GITHUB_SHA:-$(git rev-parse HEAD)}"
{ python --version; g++ --version; node --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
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
case "$1" in
prepare)
    record receipts python -B "$dir/read_archives.py" "$dir/evidence/search-inputs.zip" history
    record rays node "$dir/core_rays.mjs" 10 evidence/rays --rays-only
    record burnside python -B "$dir/check_counts.py"
    record four-targets python -B "$dir/audit_targets.py" "$dir/evidence/pr18.zip" "$dir"
    record four-witness python -B "$dir/k4q29_witness.py"
    record classify python -B "$dir/unify.py" --root history --rays evidence/rays/rays.jsonl --four "$dir/necessary84.txt" --out evidence/baseline
    record masks python -B "$dir/prepare_box_catalog.py" --catalog-dir history/47662902449/15992757601/catalogs --out evidence/raw-boxes.txt
    record catalog-test-build g++ -std=c++17 -O3 "$dir/rank_boxes_catalog_smoke.cpp" -o /tmp/bd-catalog-test
    record catalog-test /tmp/bd-catalog-test evidence/raw-boxes.txt
    cat evidence/classify.stdout
    ;;
search)
    record build g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$dir/anchor_search.cpp" -o /tmp/bd-anchor
    record small python -B "$dir/test_anchor.py" /tmp/bd-anchor
    record box-build g++ -std=c++17 -O2 "$dir/rank_boxes_smoke.cpp" -o /tmp/bd-box-test
    record box-test /tmp/bd-box-test
    record build-domain g++ -std=c++17 -O3 07-EXTREMAL/results/issue16/endpoint_search.cpp -o /tmp/bd-domain
    record q9 awk -v "p=$PART" '(NR-1)%12==p' stage/baseline/unknown-q9.txt
    record anchor python -B "$dir/q9_search.py" --solver /tmp/bd-anchor --solver-option=--catalog --solver-option=stage/raw-boxes.txt --cores evidence/q9.stdout --out evidence/anchor --budget 600000000 --probe-count 0 --plain-count 0
    record four awk -v "p=$PART" '(NR-1)%12==p' stage/baseline/unknown-four.txt
    record anchor-four python -B "$dir/q9_search.py" --solver /tmp/bd-anchor --solver-option=--catalog --solver-option=stage/raw-boxes.txt --cores evidence/four.stdout --out evidence/four --budget 900000000 --probe-count 0 --plain-count 0
    record q12 awk -v "p=$PART" '(NR-1)%12==p' stage/baseline/unknown-q12.txt
    record twelve python -B "$dir/q9_search.py" --solver /tmp/bd-domain --cores evidence/q12.stdout --out evidence/twelve --budget 1500000 --probe-count 24 --plain-count 0
    record larger awk -v "p=$PART" '(NR-1)%12==p' stage/baseline/unknown-q36.txt
    record tail python -B "$dir/q9_search.py" --solver /tmp/bd-domain --cores evidence/larger.stdout --out evidence/tail --budget 250000 --probe-count 12 --plain-count 0
    if [[ "$PART" -lt 3 ]]; then
        record fixed-build g++ -std=c++17 -O3 "$dir/fixed_pair.cpp" -o /tmp/bd-fixed
        record fixed-test python -B "$dir/test_fixed.py" /tmp/bd-fixed
        record fixed python -B "$dir/scan_pairs.py" --solver /tmp/bd-fixed --trace evidence/fixed-trace.jsonl --seed "$((1609+PART))" --pairs 800 --seconds 90 --budget 100000
    fi
    cat evidence/anchor.stdout evidence/anchor-four.stdout evidence/twelve.stdout evidence/tail.stdout
    ;;
combine)
    record receipts python -B "$dir/read_archives.py" "$dir/evidence/search-inputs.zip" evidence/inputs/history
    record verify-inputs python -B "$dir/check_shards.py" evidence/inputs/current stage
    record summary python -B "$dir/unify.py" --root evidence/inputs --rays stage/rays/rays.jsonl --four "$dir/necessary84.txt" --out evidence/result
    record witnesses python -B "$dir/report_witnesses.py" stage/rays/rays.jsonl evidence/result evidence/inputs/current
    cat evidence/summary.stdout evidence/witnesses.stdout
    ;;
*) exit 2;;
esac
