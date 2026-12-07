#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-loss-five
u=07-EXTREMAL/results/issue16-uniform
export PYTHONPATH="$PWD/$u"
mkdir -p evidence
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
  words)
    record writer python -B "$d/k135_words.py" --uniform-dir "$u" --side "$2" --words words.bin
    record compile g++ -O2 -std=c++17 "$u/check_fan_words.cpp" -o check-words
    record verify ./check-words words.bin evidence/pairs.tsv
    record counts python -c 'import json,sys; v=json.load(open("evidence/verify.stdout")); s=int(sys.argv[1]); assert (v["k"],v["q"],v["n"],v["pairs"],sum(v["histogram"]))==(135,2806965+s,213868+(s==86),9045,9045); assert sum(1 for x in open("evidence/pairs.tsv"))==9046' "$2"
    record hash sha256sum words.bin
    record compress zstd -q -T2 -5 words.bin -o evidence/words.bin.zst
    record integrity zstd -t evidence/words.bin.zst
    ;;
  joint)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    record graph python -B "$d/k135_graphs.py" --out evidence/graphs.jsonl
    record embedding python -B "$d/k135_embeddings.py" evidence/graphs.jsonl evidence/geometries.jsonl
    cnf=evidence/instance.cnf
    proof=evidence/proof.drat
    record encode python -B "$d/k135_joint.py" --case "$2" --cnf "$cnf"
    digest=$(python -c 'import json; print(json.load(open("evidence/encode.stdout"))["sha256"])')
    record regenerate env PYTHONHASHSEED=121 python -B "$d/k135_joint.py" --case "$2" --cnf duplicate.cnf
    record byte-comparison cmp "$cnf" duplicate.cnf
    record physical-hashes sha256sum "$cnf" duplicate.cnf
    record parse python -B "$d/verify_odd_dimacs.py" "$cnf" --sha256 "$digest"
    rc=0
    record solver solver/bin/cadical -t 1200 "$cnf" "$proof" || rc=$?
    case "$rc" in
      20) record check solver/bin/drat-trim "$cnf" "$proof" -t 1350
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
