#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-single-orders
previous=07-EXTREMAL/results/issue16-mixed-orders
rem=07-EXTREMAL/results/issue16-four-remaining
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
if [[ "$1" != plan && "$1" != combine ]]; then
  (cd solver && sha256sum --quiet -c SHA256SUMS)
  test "$(cat solver/head.txt)" = "$GITHUB_SHA"
  chmod +x solver/bin/*; cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
fi
case "$1" in
  plan)
    record plan python -B "$d/round.py" plan
    cp -R archives evidence/history
    ;;
  solve)
    (cd prep && sha256sum --quiet -c SHA256SUMS); test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    if [[ "$2" -ge 16 ]]; then sec=1500; else sec=750; fi
    record query python -B "$previous/batch.py" solve "$2" --seconds "$sec"
    mkdir report; cp evidence/{head.txt,judgment.json,query.exit.txt} report/
    ;;
  origins)
    (cd prep && sha256sum --quiet -c SHA256SUMS); test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    case "$2" in
      1134|1344) record origin python -B "$d/origins.py" --repo . --ci prep/history --historical "$d/historical.json" --pool "$d/previous-kernels.json" --kind "$2" --out evidence/spectra.jsonl --check "$d/original-tables.jsonl" ;;
      mixed) record origin python -B "$rem/h6-double/double.py" --base "$rem/h6-next" --repo . --ci prep/history --check ;;
      pure) record origin python -B "$previous/pure/pure.py" --repo . --ci prep/history --base "$rem/h6-next" --drat-trim solver/bin/drat-trim --check ;;
      *) exit 2 ;;
    esac ;;
  prior) record replay python -B "$d/previous.py" "$2" ;;
  combine) record combine python -B "$d/round.py" combine "$GITHUB_SHA" ;;
  *) exit 2 ;;
esac
