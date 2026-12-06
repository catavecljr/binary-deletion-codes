#!/usr/bin/env bash
set -eu
here=07-EXTREMAL/results/issue16-odd-joint
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
(cd solver && sha256sum --quiet -c SHA256SUMS)
test "$(cat solver/head.txt)" = "$GITHUB_SHA"
chmod +x solver/bin/*
cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
{ python -V; node -v; uname -a; } > evidence/versions.txt
record() {
    local name=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || rc=$?
    echo "$rc" > "evidence/$name.exit.txt"
    return "$rc"
}
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
case "$1" in
base) opts=(); digest=5505cdec314622275714e86ba0950af47900043f1943d78471571e5ab2edffe6 ;;
no-seven) opts=(--without-seven); digest=c5c09e3fd9a0d8c5153d818dca8b556749e83bc01aa0eee48b8cb4a9ca095973 ;;
order) opts=(--order-only); digest=c72ab48f6d10dcfa4c0431997d9371e62b3b0656833de6714f4c5fd64af61f41 ;;
*) exit 2 ;;
esac
cnf=evidence/instance.cnf
proof=evidence/proof.drat
record encode python -B "$here/odd_joint_cnf.py" "${opts[@]}" --cnf "$cnf"
record parse python -B "$here/verify_odd_dimacs.py" "$cnf" --sha256 "$digest"
rc=0
record solver solver/bin/cadical -t 1300 "$cnf" "$proof" || rc=$?
case "$rc" in
20) record check solver/bin/drat-trim "$cnf" "$proof" -t 1250
    grep -q 's VERIFIED' evidence/check.stdout
    status=UNSAT ;;
10) record model python -B "$here/verify_odd_dimacs.py" "$cnf" --model evidence/solver.stdout --sha256 "$digest"
    status=RELAXATION_SAT ;;
0|124) status=UNKNOWN ;;
*) exit "$rc" ;;
esac
printf '{"mode":"%s","status":"%s","solver_exit":%s,"cnf":"%s"}\n' "$1" "$status" "$rc" "$digest" > evidence/decision.json
gzip -n "$cnf"
if [[ -f "$proof" ]]; then gzip -n "$proof"; fi
