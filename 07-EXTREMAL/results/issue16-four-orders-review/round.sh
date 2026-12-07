#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-four-orders-review
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; uname -a; } > evidence/versions.txt
manifest() { (cd "$1" && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS); }
trap 'manifest evidence' EXIT
record() {
    local n=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$n.command.txt"; printf '\n' >> "evidence/$n.command.txt"
    "$@" > "evidence/$n.stdout" 2> "evidence/$n.stderr" || rc=$?
    echo "$rc" > "evidence/$n.exit.txt"; cat "evidence/$n.stderr" >&2; return "$rc"
}
case "$1" in
  source)
    record source python -B "$d/review.py" source
    cp "$d/artifacts.json" evidence/artifacts.json
    ;;
  replay)
    (cd solver && sha256sum --quiet -c SHA256SUMS); test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    (cd prep && sha256sum --quiet -c SHA256SUMS); test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*; cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    record replay python -B "$d/review.py" replay "$2" --parts 16 --originals
    ;;
  combine)
    (cd prep && sha256sum --quiet -c SHA256SUMS); test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    for dir in parts/* origins/*; do (cd "$dir" && sha256sum --quiet -c SHA256SUMS); done
    record combine python -B "$d/review.py" combine "$GITHUB_SHA"
    cp "$d/artifacts.json" "$d/README.md" 07-EXTREMAL/M4-FOUR-SHARED-ORDERS.md evidence/
    cp 07-EXTREMAL/results/issue16-single-orders/historical.json evidence/single-originals.json
    cp 07-EXTREMAL/results/issue16-mixed-orders/pure/archives.json evidence/pure-originals.json
    cp 07-EXTREMAL/results/issue16-four-remaining/h6-double/archives.json evidence/double-originals.json
    cp "$d/baseline-originals.json" evidence/baseline-originals.json
    mv prep evidence/source
    mv parts evidence/replays
    mv origins evidence/origins
    manifest evidence
    mkdir summary
    cp evidence/{head.txt,versions.txt,combine.command.txt,combine.exit.txt,combine.stdout,combine.stderr,orders-review-results.json,checked-decisions.json,artifacts.json,README.md,M4-FOUR-SHARED-ORDERS.md,*-originals.json} summary/
    cp evidence/SHA256SUMS summary/full-package.SHA256SUMS
    manifest summary
    ;;
  *) exit 2 ;;
esac
