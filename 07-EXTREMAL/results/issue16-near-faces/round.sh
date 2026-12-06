#!/usr/bin/env bash
set -eu
here=07-EXTREMAL/results/issue16-near-faces
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; uname -a; } > evidence/versions.txt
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
    record historical python -B "$here/../issue16-four-middle/frontier_inputs.py" "$here/../issue16-small-triples" evidence/old.txt evidence/old-index.jsonl
    record cores python -B "$here/../issue16-four-certificates/q12/inputs.py" core-archives evidence/old.txt evidence/rebuilt-cores.txt
    record compare cmp "$here/../issue16-four-remaining/extension-cores.txt" evidence/rebuilt-cores.txt
    record faces python -B "$here/near_saturated_faces.py" evidence/faces.json 21 22 23
    ;;
trees)
    (cd prep && sha256sum --quiet -c SHA256SUMS)
    test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    record dependencies python -m pip install --disable-pip-version-check --only-binary=:all: scipy==1.14.1 numpy==2.2.6
    record versions python -m pip freeze
    record build python -B "$here/branch_certificates.py" build "$2" "$3" 16 prep
    record replay python -B "$here/branch_certificates.py" replay "$2" "$3" 16 prep
    ;;
audit) record aggregate python -B "$here/aggregate.py" "$GITHUB_SHA" ;;
*) exit 2 ;;
esac
