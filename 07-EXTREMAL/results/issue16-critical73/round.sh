#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-critical73
u=07-EXTREMAL/results/issue16-uniform
export PYTHONPATH="$PWD/$u"
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; node -v; g++ --version; zstd --version; uname -a; } > evidence/versions.txt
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
  reductions)
    record arithmetic python -B "$d/odd_unit_three.py"
    record geometry python -B "$d/odd_unit_geometry.py"
    record skeletons python -B "$d/k73_skeletons.py"
    record screen node "$d/k73_screen.mjs"
    record totals python -c 'import json; l=lambda k:json.load(open("evidence/"+k+".stdout")); a,b,c,d=map(l,["arithmetic","geometry","skeletons","screen"]); assert (a["arithmetic_profiles"],a["surviving"],b["feasible"],len(c),len(d))==(21,16,10,34,34); assert [(i,x["k"],x["states"]) for i,x in enumerate(d) if x["states"]]==[(27,5,4),(28,5,236),(31,5,236),(33,5,1651)]'
    ;;
  words)
    record writer python -B "$d/k73_words.py" --uniform-dir "$u" --side "$2" --words words.bin
    record compile g++ -O2 -std=c++17 "$u/check_fan_words.cpp" -o check-words
    record verify ./check-words words.bin evidence/pairs.tsv
    record counts python -c 'import json,sys; v=json.load(open("evidence/verify.stdout")); s=int(sys.argv[1]); assert (v["k"],v["q"],v["n"],v["pairs"],sum(v["histogram"]))==(73,435372+s,61348+(s==47),2628,2628); assert sum(1 for x in open("evidence/pairs.tsv"))==2629' "$2"
    record hash sha256sum words.bin
    record compress zstd -q -T2 -5 words.bin -o evidence/words.bin.zst
    record integrity zstd -t evidence/words.bin.zst
    ;;
  joint)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    case "$2" in
      27) digest=c8b4e08e3345c82efbe13a47905426cb3b531b9a0395e6e481b262ca065a2bac ;;
      28) digest=37e46d33656e108d1cffb764814a1044e28d8d951792a31cab934e34d968f1a0 ;;
      31) digest=5226c4465f674c507423e76ab4d76912e02cfb48eb60eae94d7df419fa456b70 ;;
      33) digest=039083c8cfffe848f3dc45c2da92f68d4aa1bdca77411f2082d0187675ddca09 ;;
      *) exit 2 ;;
    esac
    cnf=evidence/instance.cnf
    proof=evidence/proof.drat
    record encode python -B "$d/k73_joint_cnf.py" --case "$2" --cnf "$cnf"
    record parse python -B "$d/verify_odd_dimacs.py" "$cnf" --sha256 "$digest"
    rc=0
    record solver solver/bin/cadical -t 2400 "$cnf" "$proof" || rc=$?
    case "$rc" in
      20) record check solver/bin/drat-trim "$cnf" "$proof" -t 2600
          grep -q 's VERIFIED' evidence/check.stdout; status=UNSAT ;;
      10) record model python -B "$d/verify_odd_dimacs.py" "$cnf" --model evidence/solver.stdout --sha256 "$digest"
          status=RELAXATION_SAT ;;
      0|124) status=UNKNOWN ;;
      *) exit "$rc" ;;
    esac
    printf '{"case":%s,"status":"%s","solver_exit":%s,"cnf":"%s"}\n' "$2" "$status" "$rc" "$digest" > evidence/decision.json
    gzip -n "$cnf"
    if [[ -f "$proof" ]]; then gzip -n "$proof"; fi
    ;;
  *) exit 2 ;;
esac
