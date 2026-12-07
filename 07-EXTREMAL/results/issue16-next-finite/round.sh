#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-next-finite
u=07-EXTREMAL/results/issue16-uniform
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; g++ --version; zstd --version; uname -a; } > evidence/versions.txt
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
  plan) record plan python -B "$d/private_faces.py" plan ;;
  solve)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    (cd prep && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"; test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*; cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    record query python -B "$d/private_faces.py" solve "$2"
    mkdir report; cp evidence/{head.txt,query.exit.txt,judgment.json} report/
    ;;
  combine) record combine python -B "$d/private_faces.py" combine "$GITHUB_SHA" ;;
  k81)
    record writer python -B "$d/k81_words.py" --uniform-dir "$u" --side "$2" --words words.bin
    record compile g++ -O2 -std=c++17 "$u/check_fan_words.cpp" -o check-words
    record verify ./check-words words.bin evidence/pairs.tsv
    record counts python -c 'import json,sys; r=json.load(open("evidence/verify.stdout")); s=int(sys.argv[1]); assert (r["k"],r["q"],r["n"],r["pairs"])==(81,597240+s,75844+(s==52),3240); assert sum(r["histogram"])==3240' "$2"
    record sha sha256sum words.bin
    record compress zstd -q -T2 -5 words.bin -o evidence/words.bin.zst
    record integrity zstd -t evidence/words.bin.zst ;;
  k73)
    export PYTHONPATH="$PWD/$u"
    record charge python -B "$d/odd_unit_three.py"
    record geometry python -B "$d/odd_unit_geometry.py"
    record totals python -c 'import json; a=json.load(open("evidence/charge.stdout")); b=json.load(open("evidence/geometry.stdout")); assert [a["arithmetic_profiles"],a["surviving"],b["arithmetic"],b["feasible"]]==[21,16,21,10]' ;;
  *) exit 2 ;;
esac
