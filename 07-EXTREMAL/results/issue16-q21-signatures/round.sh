#!/usr/bin/env bash
set -euo pipefail
d=$(cd "$(dirname "$0")" && pwd)
mode=$1
out=${Q21_OUT:-evidence}
mkdir -p "$out"
head=${GITHUB_SHA:-$(git rev-parse HEAD)}
printf '%s\n' "$head" > "$out/head.txt"
python --version > "$out/versions.txt"
uname -a >> "$out/versions.txt"
record() {
  local name=$1 code
  shift
  printf '%q ' "$@" > "$out/$name.command.txt"
  printf '\n' >> "$out/$name.command.txt"
  set +e
  "$@" > "$out/$name.stdout" 2> "$out/$name.stderr"
  code=$?
  set -e
  printf '%s\n' "$code" > "$out/$name.exit.txt"
  if ((code)); then tail -30 "$out/$name.stderr" >&2; return "$code"; fi
}
manifest() {
  (cd "$out" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
}
trap manifest EXIT
case "$mode" in
  tree)
    index=$2
    python -c 'import numpy,scipy; print("numpy",numpy.__version__,"scipy",scipy.__version__)' >> "$out/versions.txt"
    record build python -B "$d/build.py" "$index" "$out" --seconds 150
    record independent python -S -B "$d/check.py" "$out" --indices "$index"
    tail -1 "$out/independent.stdout";;
  sources)
    record sources python -S -B "$d/originals.py"
    record lower python -S -B "$d/lower.py"
    g++ --version >> "$out/versions.txt"
    record compile g++ -O3 -std=c++17 "$d/fusion.cpp" -o "$out/fusion"
    python - "$d/lower-seeds.json" > "$out/q22-words.txt" <<'PY'
import json,sys
print(*json.load(open(sys.argv[1]))['22'],sep='\n')
PY
    record fusion bash -c '"$1" "$2" < "$3"' _ "$out/fusion" "$out/q21-found.json" "$out/q22-words.txt"
    if [[ -f "$out/q21-found.json" ]]; then
      record positive python -S -B "$d/lower.py" --candidate "$out/q21-found.json"
    fi
    cat "$out/fusion.stdout";;
  collect)
    shards=$2
    mkdir -p "$out/certificates" "$out/portable" "$out/shard-logs"
    cp -R "$d/." "$out/portable/"
    for i in $(seq 0 16); do
      dir="$shards/q21-signature-$i-$head"
      [[ $(cat "$dir/head.txt") == "$head" && $(cat "$dir/build.exit.txt") == 0 && $(cat "$dir/independent.exit.txt") == 0 ]]
      (cd "$dir" && sha256sum --quiet -c SHA256SUMS)
      printf -v fn 'anchor-%02d.json' "$i"
      cp "$dir/$fn" "$out/certificates/"
      mkdir -p "$out/shard-logs/$i"
      cp "$dir"/*.txt "$dir"/*.stdout "$dir"/*.stderr "$dir/SHA256SUMS" "$out/shard-logs/$i/"
    done
    source="$shards/q21-sources-$head"
    [[ $(cat "$source/head.txt") == "$head" ]]
    (cd "$source" && sha256sum --quiet -c SHA256SUMS)
    for n in sources lower compile fusion; do [[ $(cat "$source/$n.exit.txt") == 0 ]]; done
    cp -R "$source" "$out/sources"
    record sources python -S -B "$out/portable/originals.py"
    record all python -S -B "$out/portable/check.py" "$out/certificates"
    record lower python -S -B "$out/portable/lower.py"
    tail -1 "$out/all.stdout";;
  *) exit 2;;
esac
