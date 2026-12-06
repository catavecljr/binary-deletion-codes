#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-uniform
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "${GITHUB_SHA:-$(git rev-parse HEAD)}"
{ python --version; node --version; g++ --version; uname -a; } > evidence/versions.txt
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
construct)
    record constructions python -B "$dir/earlier.py"
    record five-six-seven python -B "$dir/small_five.py"
    record two-loss python -B "$dir/two_high.py"
    record shared-four python -B "$dir/four_block.py"
    record five-seeds python -B "$dir/five_seed.py"
    record shared-independent python -B "$dir/check_shared.py" evidence/shared-four.stdout evidence/five-seeds.stdout
    record five-reduction node "$dir/five_69.mjs"
    record onset python -B "$dir/high_onset.py"
    record parity python -B "$dir/parity_onset.py" --full 30 41 --word-dir evidence/parity-words
    record parity-independent python -B "$dir/parity_words.py" evidence/parity-words
    record binary python -B "$dir/small_capacity.py"
    record finite-gains python -B "$dir/five_gain.py" --out evidence/gains.jsonl
    record defective python -B "$dir/defect_faces.py" --out evidence/price-exclusions.jsonl
    cat evidence/constructions.stdout evidence/defective.stdout
    ;;
five|five-audit)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    if [[ $1 == five ]]; then
        (cd cuts && sha256sum --quiet -c SHA256SUMS)
        test "$(cat cuts/head.txt)" = "$GITHUB_SHA"
        record endpoints python -B "$dir/five_endpoints.py" work "$PART"
    else
        (cd constructions && sha256sum --quiet -c SHA256SUMS)
        test "$(cat constructions/head.txt)" = "$GITHUB_SHA"
        record basis python -B "$dir/five_basis.py" --archives prior-zips --fetch --checker solver/bin/drat-trim --orbits constructions/two-loss.stdout --out evidence/old-proofs
        record classification python -B "$dir/five_endpoints.py" audit "$GITHUB_SHA"
        cat evidence/basis.stdout evidence/classification.stdout
    fi
    ;;
proof)
    for d in cuts solver; do
        (cd "$d" && sha256sum --quiet -c SHA256SUMS)
        test "$(cat "$d/head.txt")" = "$GITHUB_SHA"
    done
    chmod +x solver/bin/*
    cp solver/{checker-head.stdout,programs.stdout,cadical-version.stdout} evidence/
    record pack python -B "$dir/run_proof.py" "$PART"
    cat evidence/pack.stdout
    ;;
audit)
    record faces python -B "$dir/faces.py" --proofs shards --head "$GITHUB_SHA" --out evidence/spectra.jsonl
    cat evidence/faces.stdout
    ;;
*) exit 2;;
esac
