#!/usr/bin/env bash
set -eu
here=07-EXTREMAL/results/issue16-four-remaining
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; uname -a; } > evidence/versions.txt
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
if [[ $1 == words ]]; then
    record words python -B "$here/cross_witnesses.py"
    record compare cmp "$here/cross-witnesses.jsonl" evidence/words.stdout
    record q12 python -B "$here/q12_extension.py" "$here/../issue16-three" evidence/q12-ledger.json
    record ledger cmp "$here/q12-extension-ledger.json" evidence/q12-ledger.json
    record bases python -B "$here/extension_inputs.py" "$here/../issue16-four-small" --out evidence/bases
    record historical python -B "$here/../issue16-four-middle/frontier_inputs.py" "$here/../issue16-small-triples" evidence/old.txt evidence/old-index.jsonl
    record cores python -B "$here/../issue16-four-certificates/q12/inputs.py" core-archives evidence/old.txt evidence/rebuilt-cores.txt
    record compare-cores cmp "$here/extension-cores.txt" evidence/rebuilt-cores.txt
    record compiler c++ --version
    record compile c++ -std=c++17 -O2 "$here/extend_spectra.cpp" -o enumerate
    for spec in '7 21 3' '12 35 4' '14 40 1' '18 50 1' '19 52 3'; do
        read -r q n min_high <<< "$spec"
        record "extension-$q" ./enumerate "$q" "$n" "$min_high" "evidence/bases/$q.txt" evidence/rebuilt-cores.txt
    done
    record check-targets python -B "$here/join.py" targets
    record orient-compiler c++ -std=c++17 -O2 "$here/../issue16-four-middle/orient_types.cpp" -o retained
    for spec in '18 50 9 4' '19 52 10 18'; do
        read -r q n high count <<< "$spec"
        record "ceiling-$q" python -B "$here/high_ceiling.py" 07-EXTREMAL/results "$q" "$n" "$high" "evidence/ceiling-$q.txt"
        test "$(wc -l < "evidence/ceiling-$q.txt")" -eq "$count"
        record "orient-$q" ./retained "$q" "$n" evidence/rebuilt-cores.txt "evidence/ceiling-$q.txt" 0 1
        test ! -s "evidence/orient-$q.stdout"
    done
elif [[ $1 == fetch ]]; then
    record fetch python -B "$here/join.py" fetch
elif [[ $1 == partition ]]; then
    record partition python -B "$here/low-six/review.py" --repo . --ci archives --mode "$2" --shard "$3" 12 --out evidence/tables.txt
elif [[ $1 == join ]]; then
    record verify python -B "$here/join.py" join "$GITHUB_SHA"
elif [[ $1 == follow-join ]]; then
    record verify python -B "$here/follow_audit.py" join "$GITHUB_SHA"
else
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{checker-head.stdout,programs.stdout,cadical-version.stdout} evidence/
    case "$1" in
        q21) record decision python -B "$here/q21_partition.py" "$2" ;;
        follow) record decision python -B "$here/follow.py" "$2" ;;
        *) record decision python -B "$here/decide.py" "$1" "$2" ;;
    esac
    if [[ $1 == follow || $1 == q21 ]]; then
        record summary python -B "$here/follow_audit.py" pack "$1" "$2"
    fi
fi
