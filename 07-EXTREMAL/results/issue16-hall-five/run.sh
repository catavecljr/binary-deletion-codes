#!/usr/bin/env bash
set -eu
here=07-EXTREMAL/results/issue16-hall-five
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ g++ --version; python -V; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record(){
    local n=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$n.command.txt"
    "$@" > "evidence/$n.stdout" 2> "evidence/$n.stderr" || rc=$?
    echo "$rc" > "evidence/$n.exit.txt"
    cat "evidence/$n.stderr" >&2
    if [[ "$n" != caps ]]; then cat "evidence/$n.stdout"; fi
    return "$rc"
}
case "$1" in
    shard)
        record compile g++ -O3 -std=c++17 -Wall -Wextra "$here/hall.cpp" -o scan
        record caps ./scan "$2" 48 07-EXTREMAL/results/issue16-four-remaining/extension-cores.txt
        record check python -B "$here/audit.py" check "$2"
        record lengths python -B "$here/audit.py" lengths caps.stdout
        record rigid python -B "$here/audit.py" rigid lengths.txt
        record spectra python -B "$here/audit.py" spectra rigid.txt
        ;;
    collect)
        for p in parts/*; do (cd "$p" && sha256sum --quiet -c SHA256SUMS); done
        record collect python -B "$here/audit.py" collect 48
        ;;
    *) exit 2;;
esac
