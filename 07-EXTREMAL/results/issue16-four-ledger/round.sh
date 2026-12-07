#!/usr/bin/env bash
set -eu
here=07-EXTREMAL/results/issue16-four-ledger
remaining=07-EXTREMAL/results/issue16-four-remaining
near=07-EXTREMAL/results/issue16-near-faces
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; gh --version; uname -a; } > evidence/versions.txt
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
source)
    record words python -B "$remaining/cross_witnesses.py"
    record compare-words cmp "$remaining/cross-witnesses.jsonl" evidence/words.stdout
    record catalog python -B "$remaining/q12_extension.py" "$remaining/../issue16-three" evidence/q12-ledger.json
    record compare-q12 cmp "$remaining/q12-extension-ledger.json" evidence/q12-ledger.json
    record fetch-six python -B "$here/finite.py" h6-inputs
    record six python -B "$remaining/h6-next/review.py" --repo . --ci originals --check-trace "$remaining/h6-next/witnesses.jsonl"
    record double python -B "$remaining/h6-double/double.py" --repo . --ci originals --base "$remaining/h6-next" --check
    record legacy python -B "$remaining/../issue16-four-middle/frontier_inputs.py" "$remaining/../issue16-small-triples" evidence/old.txt evidence/old-index.jsonl
    record cores python -B "$remaining/../issue16-four-certificates/q12/inputs.py" original-cores evidence/old.txt evidence/rebuilt-cores.txt
    record compare-cores cmp "$remaining/extension-cores.txt" evidence/rebuilt-cores.txt
    record faces python -B "$near/near_saturated_faces.py" evidence/faces.json 21 22 23
    record compare-faces python -B "$here/trees.py" inputs
    ;;
trees) record trees python -B "$here/trees.py" "$2" ;;
aggregate)
    (cd priors && sha256sum --quiet -c SHA256SUMS)
    for d in parts/*; do
        (cd "$d" && sha256sum --quiet -c SHA256SUMS)
        test "$(cat "$d/head.txt")" = "$GITHUB_SHA"
    done
    record combine python -B "$here/finite.py" aggregate "$GITHUB_SHA"
    mkdir -p short-decisions/0 short-decisions/2 short-decisions/7
    for i in 0 2 7; do cp "parts/finite-probe-$i-$GITHUB_SHA/case/decision.json" "short-decisions/$i/"; done
    record short-cover python -B "$here/short_core_cover.py" "$here/short-kernels.txt" "originals/852a0c0ac0d86d197368a02807197e8d33437b10" evidence/short --decisions short-decisions
    cp priors/{words.stdout,six.stdout,double.stdout,compare-words.exit.txt,compare-q12.exit.txt} evidence/
    ;;
*)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    case "$1" in
    replay) record replay python -B "$here/replay.py" "$2" "$3" ;;
    query) record query python -B "$here/finite.py" query "$2" ;;
    block)
        record control python -B "$remaining/h6-block/block.py" --repo . selftest
        rc=0
        record decision python -B "$remaining/h6-block/block.py" --repo . solve --out evidence/block --bin solver/bin --head "$GITHUB_SHA" --seconds 900 --proof-seconds 900 || rc=$?
        if [[ "$rc" == 0 ]]; then
            record audit python -B "$remaining/h6-block/block.py" --repo . audit --out evidence/block --bin solver/bin --head "$GITHUB_SHA"
        else
            test "$rc" = 2
            record incomplete python -c 'import json; assert json.load(open("evidence/block/result.json"))["status"]=="UNKNOWN"'
        fi
        ;;
    *) exit 2 ;;
    esac ;;
esac
