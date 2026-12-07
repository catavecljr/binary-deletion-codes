#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-loss-five
export PYTHONPATH="$PWD/07-EXTREMAL/results/issue16-uniform"
mkdir -p evidence original
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
trap '(cd evidence && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local label=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$label.command.txt"
    printf '\n' >> "evidence/$label.command.txt"
    "$@" > "evidence/$label.stdout" 2> "evidence/$label.stderr" || rc=$?
    echo "$rc" > "evidence/$label.exit.txt"
    return "$rc"
}
arg=$1
{ python -V; node -v; cc --version; gh --version; uname -a; } > evidence/versions.txt
case "$arg" in
    geometry)
        record reproduce bash "$d/round.sh"
        record compare python -c 'import json,sys; assert json.load(open("evidence/totals.stdout")) == json.load(open(sys.argv[1]))["geometry"]["fields"]' "$d/originals.json"
        ;;
    85|86)
        # The original word builder creates its evidence directory at entry.
        record reproduce bash "$d/joint.sh" words "$arg"
        record compare python -c 'import json,sys,itertools; w=json.load(open(sys.argv[1]))["words"][int(sys.argv[2])-85]["fields"]; v=json.load(open("evidence/verify.stdout")); assert (v["q"],v["n"],v["histogram"],v["pairs"])==(w["q"],w["n"],[0,0,0,0,9045],9045); assert open("evidence/hash.stdout").read().split()[0]==w["physical_words"]; rows=[tuple(map(int,line.split())) for line in open("evidence/pairs.tsv").readlines()[1:]]; assert sorted(rows)==[(a,b,4) for a,b in itertools.combinations(range(135),2)]' "$d/originals.json" "$arg"
        ;;
    proof)
        i=$2
        record checker-head git -C checker-source rev-parse HEAD
        test "$(cat evidence/checker-head.stdout)" = 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
        record build cc -O2 checker-source/drat-trim.c -lm -o drat-trim
        record checker-bin sha256sum drat-trim
        record graphs python -B "$d/k135_graphs.py" --out evidence/graphs.jsonl
        record embeddings python -B "$d/k135_embeddings.py" evidence/graphs.jsonl evidence/geometries.jsonl
        record encode python -B "$d/k135_joint.py" --case "$i" --cnf fresh.cnf
        id=$(jq -er --arg i "$i" '.cases[$i].id' "$d/originals.json")
        api="repos/catavecljr/binary-deletion-codes/actions/artifacts/$id"
        record metadata gh api "$api"
        record source-binding jq -e --slurpfile original "$d/originals.json" --arg i "$i" '($original[0].cases[$i]) as $c | .id==$c.id and .workflow_run.id==$c.run and .workflow_run.head_sha==$c.head and .digest==("sha256:"+$c.zip_sha256) and (.expired|not)' evidence/metadata.stdout
        echo "gh api $api/zip > original.zip" > evidence/download.command.txt
        rc=0
        gh api "$api/zip" > original.zip 2>evidence/download.stderr || rc=$?
        echo "$rc" > evidence/download.exit.txt
        test "$rc" = 0
        record physical python -B "$d/original.py" "$i" original.zip fresh.cnf original
        record parse python -B "$d/verify_odd_dimacs.py" fresh.cnf --sha256 "$(jq -er '.physical["instance.cnf"]' evidence/physical.stdout)"
        record verify ./drat-trim fresh.cnf original/proof.drat -t 9000
        record verdict python -c 'from pathlib import Path; s=Path("evidence/verify.stdout").read_bytes().splitlines(); assert [x for x in s if x.startswith(b"s ")]==[b"s VERIFIED"]; print("s VERIFIED")'
        ;;
    *) exit 2 ;;
esac
