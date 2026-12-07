#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-double-1244
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; uname -a; } > evidence/versions.txt
manifest() { (cd "$1" && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS); }
check() { (cd "$1" && sha256sum --quiet -c SHA256SUMS); test "$(cat "$1/head.txt")" = "$GITHUB_SHA"; }
trap 'manifest evidence' EXIT
record() {
    local n=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$n.command.txt"; printf '\n' >> "evidence/$n.command.txt"
    "$@" > "evidence/$n.stdout" 2> "evidence/$n.stderr" || rc=$?
    echo "$rc" > "evidence/$n.exit.txt"; cat "evidence/$n.stderr" >&2; return "$rc"
}
case "$1" in
  remainder)
    record remainder python -B "$folder/tail_remainder.py"
    python -c 'import json; print("parts="+json.dumps(list(range(json.load(open("evidence/plan.json"))["shards"]))))' >> "$GITHUB_OUTPUT"
    ;;
  source)
    record mod4 python -B "$folder/remaining_mod4.py"
    record source python -B "$folder/reduction.py" source
    cp "$folder/sources.json" evidence/
    cp evidence/{head.txt,versions.txt,source.command.txt,source.exit.txt,sources.json} archives/
    manifest archives
    ;;
  graph)
    check prep
    record enumerate python -B "$folder/reduction.py" graph "$2"
    ;;
  census)
    check prep
    for d in parts/*; do check "$d"; done
    record census python -B "$folder/reduction.py" census "$GITHUB_SHA"
    python -c "import json; s=json.load(open('evidence/plan.json'))['shards']; print('parts='+json.dumps(list(range(s))))" >> "$GITHUB_OUTPUT"
    ;;
  solve)
    check solver; check prep
    chmod +x solver/bin/*; cp solver/{programs.stdout,checker-head.stdout,cadical-version.stdout} evidence/
    record solve python -B "$folder/reduction.py" solve "$2"
    mkdir report; cp evidence/{head.txt,decisions.json,solve.exit.txt} report/
    ;;
  finish)
    check prep
    record finish python -B "$folder/reduction.py" finish "$GITHUB_SHA"
    cp prep/{all-tables.jsonl,graphs.json,counts.json,plan.json} evidence/
    cp "$folder/sources.json" evidence/
    ;;
  *) exit 2 ;;
esac
