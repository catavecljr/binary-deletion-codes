#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-uniform
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; uname -a; } > evidence/versions.txt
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
