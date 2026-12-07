#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-critical127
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
  cores)
    record arithmetic python -B "$d/k127_cases.py" --out evidence/arithmetic.jsonl
    record anchors python -B "$d/k127_anchors.py" evidence/arithmetic.jsonl --out evidence/anchors.jsonl
    record graphs python -B "$d/k127_graphs.py" evidence/anchors.jsonl --out evidence/graphs.jsonl
    record cores python -B "$d/k127_embeddings.py" evidence/graphs.jsonl --out cores.jsonl
    record hashes sha256sum evidence/arithmetic.jsonl evidence/anchors.jsonl evidence/graphs.jsonl cores.jsonl
    record fixed python -c 'from pathlib import Path; h=[s.split()[0] for s in Path("evidence/hashes.stdout").read_text().splitlines()]; assert h==["a1b074da358d545b7113c1c10f273db6a6f9221aa70c7435d61000473d8c0e7f","9d9580808b82b2a17c018f9fa8c0e6f2b859be2b71daf16fb952815cfe7056fd","0f865cb3bf558ae0841f04b7964669271501e30ca7a58c9a978d7bc1a725f29e","247a18311addd7f48d567992acfd88b811488de7aec8fd37ed3aab201ef720b7"]'
    record compress zstd -q -T2 -5 cores.jsonl -o evidence/cores.jsonl.zst
    ;;
  price)
    (cd inputs && sha256sum --quiet -c SHA256SUMS)
    test "$(cat inputs/head.txt)" = "$GITHUB_SHA"
    record unpack zstd -q -d inputs/cores.jsonl.zst -o cores.jsonl
    left=$((1357*$2))
    right=$((left+1357))
    record price node "$d/k127_price.mjs" cores.jsonl --range "$left" "$right"
    record count python -c 'import json,sys; a=list(map(json.loads,open("evidence/price.stdout"))); l,r=map(int,sys.argv[1:]); assert [x["i"] for x in a]==list(range(l,r)); print(json.dumps({"from":l,"to_exclusive":r,"open":sum(x["status"]=="open" for x in a)}))' "$left" "$right"
    ;;
  totals)
    for path in inputs/*; do (cd "$path" && sha256sum --quiet -c SHA256SUMS); test "$(cat "$path/head.txt")" = "$GITHUB_SHA"; done
    record sum python -c 'from pathlib import Path; import json; from collections import Counter; rows=sorted((json.loads(s) for p in Path("inputs").glob("*/price.stdout") for s in p.read_text().splitlines()),key=lambda r:r["i"]); assert [x["i"] for x in rows]==list(range(5428)); assert all(r["status"] in ("open","row-cap","no-face") for r in rows); print(json.dumps({"status":Counter(r["status"] for r in rows),"profiles":Counter(r["profile"] for r in rows if r["status"]=="open"),"remaining":[r["i"] for r in rows if r["status"]=="open"]}))'
    ;;
  words)
    record writer python -B "$d/k127_words.py" --uniform-dir "$u" --side "$2" --words words.bin
    record compile g++ -O2 -std=c++17 "$u/check_fan_words.cpp" -o check-words
    record verify ./check-words words.bin evidence/pairs.tsv
    record counts python -c 'import json,sys; a=json.load(open("evidence/verify.stdout")); w=json.load(open("evidence/writer.stdout")); s=int(sys.argv[1]); q=2333625+s; n=189004+(s==81); assert (a["k"],a["q"],a["n"],a["pairs"],sum(a["histogram"]),w["actual_labels"])==(127,q,n,8001,8001,q); assert sum(1 for r in open("evidence/pairs.tsv"))==8002' "$2"
    record hash sha256sum words.bin
    record compress zstd -q -T2 -5 words.bin -o evidence/words.bin.zst
    record integrity zstd -t evidence/words.bin.zst
    ;;
  *) exit 2 ;;
esac
