#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-four-small
prior=07-EXTREMAL/results/issue16-three
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "${GITHUB_SHA:-$(git rev-parse HEAD)}"
{ python --version; g++ --version; uname -a; } > evidence/versions.txt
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
geometry)
    record small-words python -B "$dir/small_witnesses.py"
    record grids python -B "$dir/four_frontier.py"
    record cross python -B "$dir/cross_letter.py"
    record layers python -B "$dir/shifted_layers.py" "$prior" --remaining evidence/remaining-layers.txt
    test ! -s evidence/remaining-layers.txt
    record twenty python -B "$dir/q20_reduction.py" "$prior"
    record sixteen python -B "$dir/q16_reduction.py" evidence/twenty.stdout
    record density python -B "$dir/quartic_frontier.py"
    record independent-words python -B "$dir/independent_words.py" evidence/small-words.stdout evidence/grids.stdout
    record binary-compile g++ -std=c++17 -O2 -Wall -Wextra -pedantic "$dir/small_four.cpp" -o /tmp/bd-four-small
    record binary6 /tmp/bd-four-small 2 6
    record binary7 /tmp/bd-four-small 2 7
    record ternary10 /tmp/bd-four-small 3 10
    record ternary11 python -B "$dir/dense_counts.py" "$prior" 3 11 --output evidence/three-eleven.txt
    test ! -s evidence/three-eleven.txt
    ;;
spectra)
    record counts python -B "$dir/dense_counts.py" "$prior" "$Q" "$N" --output evidence/targets.txt
    cat evidence/counts.stdout
    ;;
orders)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    for sub in spectra/four-spectra-*; do
        (cd "$sub" && sha256sum --quiet -c SHA256SUMS)
        test "$(cat "$sub/head.txt")" = "$GITHUB_SHA"
    done
    record solve python -B "$dir/hosted_orders.py" spectra solver/bin evidence/raw "$PART"
    cat evidence/solve.stdout
    ;;
batch)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    for sub in spectra/four-spectra-*; do
        (cd "$sub" && sha256sum --quiet -c SHA256SUMS)
    done
    record fixture python -B "$dir/batches.py" --smoke --bin solver/bin --out evidence/fixtures
    if ((PART<5)); then
        record private python -B "$dir/private_queries.py" "$PART"
    elif ((PART==5)); then
        record sixteen-word python -B "$dir/endpoint_queries.py" sixteen word
    elif ((PART==6)); then
        record twenty-word python -B "$dir/endpoint_queries.py" twenty word
    elif ((PART==7)); then
        mkdir -p evidence/cuts
        record cut-build g++ -std=c++17 -O3 -Wall -Wextra "$prior/cut_catalog.cpp" -o /tmp/bd-four-cuts
        for kind in 422 442 443 444; do
            record "rank-$kind" /tmp/bd-four-cuts "$kind" 0 "evidence/cuts/$kind.tsv" --all
        done
        record sixteen-packing python -B "$dir/endpoint_queries.py" sixteen packing
    fi
    record solve python -B "$dir/batches.py" --head "$GITHUB_SHA" --inputs spectra --bin solver/bin --out evidence/raw --part "$PART"
    cat evidence/solve.stdout
    ;;
audit)
    record checked python -B "$dir/audit.py" "$GITHUB_SHA" spectra orders
    record batch-partition python -B "$dir/audit_batch.py" "$GITHUB_SHA" spectra batches
    record words python -B "$dir/small_witnesses.py"
    record independent-words python -B "$dir/independent_words.py" evidence/words.stdout
    cat evidence/checked.stdout
    cat evidence/batch-partition.stdout
    ;;
library)
    python -m venv /tmp/bd-four-venv
    py=/tmp/bd-four-venv/bin/python
    record wheels "$py" -m pip download --only-binary=:all: -d /tmp/bd-four-wheels ortools==9.12.4544
    record hashes sha256sum /tmp/bd-four-wheels/*
    record install "$py" -m pip install --no-index --find-links=/tmp/bd-four-wheels ortools==9.12.4544
    record packages "$py" -m pip freeze
    read -ra alphabets <<< "$ALPHABETS"
    record construct "$py" -B "$dir/face_library.py" --seconds 30 "${alphabets[@]}"
    record heuristic-compile g++ -std=c++17 -O3 -Wall -Wextra "$dir/seek_four.cpp" -o /tmp/bd-four-extend
    for q in "${alphabets[@]}"; do
        case "$q" in
        4|5|6|7|8|9|10|11) record "extend-$q" "$py" -B "$dir/more_words.py" "$q" /tmp/bd-four-extend;;
        21|22|23|25) record "near-$q" "$py" -B "$dir/near_counts.py" "$prior" "$q" "$((2*q+15))" --new-q20-cut --seconds 120;;
        esac
    done
    cat evidence/construct.stdout
    ;;
*) exit 2;;
esac
