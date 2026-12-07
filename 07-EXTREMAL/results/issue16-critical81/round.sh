#!/usr/bin/env bash
set -eu
here=07-EXTREMAL/results/issue16-critical81
uniform=07-EXTREMAL/results/issue16-uniform
export PYTHONPATH="$PWD/$uniform"
mkdir -p evidence
git rev-parse HEAD >evidence/head.txt
test "$(cat evidence/head.txt)" = "${GITHUB_SHA:-$(git rev-parse HEAD)}"
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local label=$1 code=0
    shift
    printf '%q ' "$@" >"evidence/$label.command.txt"
    printf '\n' >>"evidence/$label.command.txt"
    "$@" >"evidence/$label.stdout" 2>"evidence/$label.stderr" || code=$?
    printf '%s\n' "$code" >"evidence/$label.exit.txt"
    cat "evidence/$label.stderr" >&2
    return "$code"
}
record python-version python -V
record node-version node -v
record compiler g++ --version
record zstd-version zstd --version
record system uname -a
record high-types python -B "$here/odd_onset.py"
record faces node "$here/odd_sharp_faces.mjs"
record skeletons node "$here/odd_loss_three.mjs"
record compile-words g++ -O2 -std=c++17 "$uniform/check_fan_words.cpp" -o check-words
for side in 51 52; do
    word="words-$side.bin"
    record "write-$side" python -B "$here/k81_words.py" --uniform-dir "$uniform" --side "$side" --words "$word"
    record "check-$side" ./check-words "$word" "evidence/pairs-$side.tsv"
    record "hash-$side" sha256sum "$word"
    record "compress-$side" zstd -q -T2 -5 "$word" -o "evidence/$word.zst"
    record "integrity-$side" zstd -t "evidence/$word.zst"
done
record encode python -B "$here/odd_joint_cnf.py" --without-seven --cnf evidence/no-seven.cnf
record parse python -B "$here/verify_odd_dimacs.py" evidence/no-seven.cnf --sha256 c5c09e3fd9a0d8c5153d818dca8b556749e83bc01aa0eee48b8cb4a9ca095973
if [[ ! -d checker-source ]]; then
    record checker-fetch git clone https://github.com/marijnheule/drat-trim.git checker-source
    record checker-checkout git -C checker-source checkout --detach 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
fi
record checker-head git -C checker-source rev-parse HEAD
test "$(cat evidence/checker-head.stdout)" = 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
record packages sudo apt-get -qq update
record download apt-get download cadical
record package-version dpkg-deb -f cadical_*.deb Version
record unpack dpkg-deb -x cadical_*.deb local-cadical
record solver-version local-cadical/usr/bin/cadical --version
record checker-compile cc -O2 checker-source/drat-trim.c -lm -o drat-trim
record tools sha256sum cadical_*.deb checker-source/drat-trim.c local-cadical/usr/bin/cadical drat-trim
rc=0
record solve local-cadical/usr/bin/cadical -t 1300 evidence/no-seven.cnf evidence/no-seven.drat || rc=$?
test "$rc" -eq 20
record proof ./drat-trim evidence/no-seven.cnf evidence/no-seven.drat -t 1250
grep -q 's VERIFIED' evidence/proof.stdout
record compress-proof gzip -n evidence/no-seven.cnf evidence/no-seven.drat
record conclusions python -B "$here/conclusions.py" evidence
