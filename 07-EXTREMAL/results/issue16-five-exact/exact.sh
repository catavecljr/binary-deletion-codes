#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-five-exact
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; uname -a; gh --version; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record(){
    local n=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$n.command.txt"
    "$@" > "evidence/$n.stdout" 2> "evidence/$n.stderr" || rc=$?
    echo "$rc" > "evidence/$n.exit.txt"
    cat "evidence/$n.stderr" >&2
    cat "evidence/$n.stdout"
    return "$rc"
}
check(){
    (cd "$1" && sha256sum --quiet -c SHA256SUMS)
    test "$(cat "$1/head.txt")" = "$GITHUB_SHA"
}
if [[ "$1" != prepare ]]; then check prep; fi
if [[ "$1" = replay || "$1" = core ]]; then
    check solver
    chmod +x solver/bin/*
    cp solver/{checker-head.stdout,programs.stdout} evidence/
fi
case "$1" in
    prepare) record audit python -B "$folder/proofs.py" prepare ;;
    core)
        record download curl -fLsS --retry 3 -o source.zip https://github.com/catavecljr/binary-deletion-codes/releases/download/extremal-preprint-v0.3.0/hall-five-independent.zip
        record predecessors python -B "$folder/predecessors.py"
        record audit python -B "$folder/core8.py"
        ;;
    replay) record audit python -B "$folder/proofs.py" replay "$2" ;;
    total)
        check independent
        for p in parts/*; do check "$p"; done
        record audit python -B "$folder/proofs.py" total
        ;;
    *) exit 2;;
esac
