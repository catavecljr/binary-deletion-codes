#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-uniform
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; node --version; uname -a; } > evidence/versions.txt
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
record onsets python -B "$dir/projected_price.py"
record diagonal-arithmetic python -B "$dir/diagonal_price.py"
record diagonal-price python -B -c "import sys; sys.path.insert(0,'$dir'); from diagonal import check_prices; print(check_prices())"
record codes python -B "$dir/projected_codes.py" generate evidence/words
record codes-independent python -B "$dir/projected_codes.py" verify evidence/words
record finite-field python -B "$dir/finite_field.py"
record low-strips python -B "$dir/low_strips.py"
record left-plans python -B "$dir/left_diagonal.py" --full
record seven-local python -B "$dir/seven_price_local.py"
record seven-two node "$dir/seven_price_two.mjs" --rows
record negative-generate python -B "$dir/negative_band_words.py" generate evidence/negative-words
record negative-independent python -B "$dir/negative_band_words.py" verify evidence/negative-words
record ten-words python -B "$dir/fan_check.py" "$dir/fan-words.json"
record ten-reconstruct python -B -c "import json,sys;from pathlib import Path;sys.path.insert(0,'$dir');from fan import construct; data=json.loads(Path('$dir/fan-words.json').read_text());assert construct(return_rows=True)==data['rows'];print(len(data['rows']))"
record regular-blocks python -B -c "import sys,json;sys.path.insert(0,'$dir');from fan import construct;print(json.dumps([construct(shape=(d,d),regular=True) for d in range(4,8)]))"
record fan-onsets python -B "$dir/fan_onset.py"
record fan-exact python -B "$dir/fan_exact.py"
record fan-density python -B "$dir/fan_density.py"
record fan-additive python -B "$dir/fan_additive.py"
