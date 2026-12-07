#!/usr/bin/env bash
set -eu
mkdir evidence original
root=07-EXTREMAL/results/issue16-loss-five
api=repos/catavecljr/binary-deletion-codes/actions/artifacts/16038844100
archive=f0a6614980f97a41e46f4460752db1b2a75bac2f91980790a55bec365919677b
source_head=cca760d1d1dd7104eee6d15cc14ec275dddf0e90
cnf=81bf891119f7f736d372dc097a85f3e57f37946b918b0ab1c1c8a2e79e45b446
proof=7bcf7889ad9ed7ac17971ec4b7764f7292957ff5ce5842b0c0e52c3cde0fcf2c
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || rc=$?
    echo "$rc" > "evidence/$name.exit.txt"
    return "$rc"
}
{ python -V; gcc --version; gh --version; uname -a; git -C checker-source rev-parse HEAD; } > evidence/versions.txt
record meta gh api "$api"
jq -e --arg d "sha256:$archive" --arg s "$source_head" '.digest==$d and .workflow_run.id==47768205924 and .workflow_run.head_sha==$s' evidence/meta.stdout
echo "gh api $api/zip > original.zip" > evidence/download.command.txt
rc=0
gh api "$api/zip" > original.zip 2>evidence/download.stderr || rc=$?
echo "$rc" > evidence/download.exit.txt
test "$rc" = 0
echo "$archive  original.zip" > evidence/original-checksums.txt
record archive sha256sum -c evidence/original-checksums.txt
record extract unzip -q original.zip -d original
record members bash -c 'cd original && sha256sum -c SHA256SUMS'
test "$(cat original/head.txt)" = "$source_head"
test "$(cat original/solver.exit.txt)" = 20
grep -q 's TIMEOUT' original/check.stdout
printf '%s  %s\n' "$cnf" original/instance.cnf "$proof" original/proof.drat > evidence/case-checksums.txt
record formula-proof sha256sum -c evidence/case-checksums.txt
record parse python -B "$root/verify_odd_dimacs.py" original/instance.cnf --sha256 "$cnf"
record build cc -O2 checker-source/drat-trim.c -lm -o drat-trim
record checker-hash sha256sum drat-trim
record verify ./drat-trim original/instance.cnf original/proof.drat -t 14400
record verdict grep -F 's VERIFIED' evidence/verify.stdout
printf '{"case":93,"solver_exit":20,"check_exit":0,"status":"UNSAT","source":"%s","cnf":"%s","proof":"%s"}\n' "$source_head" "$cnf" "$proof" > evidence/decision.json
