#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-mixed-orders
previous=ca757360577e93fdff111f2229e5e42b21659d6c
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; uname -a; } > evidence/versions.txt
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
case "$1" in
  plan)
    record plan python -B "$d/batch.py" plan
    mkdir -p "evidence/original/$previous"
    cp "archives/$previous/next-proof-0-$previous.zip" "evidence/original/$previous/"
    ;;
  solve|pure)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    (cd prep && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"; test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*; cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    if [[ "$1" == pure ]]; then
      record replay python -B "$d/pure/pure.py" --repo . --ci prep/original --base 07-EXTREMAL/results/issue16-four-remaining/h6-next --drat-trim solver/bin/drat-trim --check
    else
      part=$2
      if [[ "$part" -ge 16 ]]; then seconds=1500; else seconds=750; fi
      record query python -B "$d/batch.py" solve "$part" --seconds "$seconds"
      mkdir report; cp evidence/{head.txt,judgment.json,query.exit.txt} report/
    fi
    ;;
  combine) record combine python -B "$d/batch.py" combine "$GITHUB_SHA" ;;
  *) exit 2 ;;
esac
