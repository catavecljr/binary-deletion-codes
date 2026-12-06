#!/usr/bin/env bash
set -eu
here=07-EXTREMAL/results/issue16-four-highs
results=07-EXTREMAL/results
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; g++ --version; gh --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || rc=$?
    echo "$rc" > "evidence/$name.exit.txt"
    cat "evidence/$name.stderr" >&2
    cat "evidence/$name.stdout"
    return "$rc"
}
case "$1" in
    prepare)
        record old python -B "$results/issue16-four-middle/frontier_inputs.py" "$results/issue16-small-triples" evidence/old.txt evidence/old-index.jsonl
        record cores python -B "$results/issue16-four-certificates/q12/inputs.py" archives evidence/old.txt evidence/cores.txt
        record compare cmp "$results/issue16-four-remaining/extension-cores.txt" evidence/cores.txt
        ;;
    collect)
        record merge python -B "$here/collect_four_high.py" collect "$2" 32 evidence --inputs parts
        record plan python -B "$here/survey.py" plan "$2"
        ;;
    probe)
        (cd solver && sha256sum --quiet -c SHA256SUMS)
        test "$(cat solver/head.txt)" = "$GITHUB_SHA"
        test "$(cat census/head.txt)" = "$GITHUB_SHA"
        chmod +x solver/bin/*
        cp solver/{checker-head.stdout,programs.stdout,cadical-version.stdout} evidence/
        record query python -B "$here/survey.py" probe "$2" "$3"
        mkdir -p report
        cp evidence/{head.txt,judgment.json,query.exit.txt} report/
        ;;
    audit)
        record audit python -B "$here/survey.py" audit "$2" "$GITHUB_SHA"
        ;;
    *) exit 2 ;;
esac
