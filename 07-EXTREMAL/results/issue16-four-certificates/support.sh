#!/usr/bin/env bash
set -eu
base=07-EXTREMAL/results
here=$base/issue16-four-certificates
mkdir -p archives evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; uname -a; gh --version; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 code=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || code=$?
    echo "$code" > "evidence/$name.exit.txt"
    cat "evidence/$name.stderr" >&2
    cat "evidence/$name.stdout"
    return "$code"
}
record initial python -B "$base/issue16-four-middle/frontier_inputs.py" "$base/issue16-small-triples" evidence/old.txt evidence/old-index.jsonl
record sources python -B "$base/issue16-four-coupled/sources.py" archives evidence/old.txt evidence/cores.txt
test "$(wc -l < evidence/cores.txt)" -eq 205
record fetch python -B "$here/support_inputs.py" fetch archives
audit=(python -B "$here/face_odd_cases.py" --cores evidence/cores.txt "$base/issue16-three")
record faces "${audit[@]}" 4/13/15/15 5/15/19/19 5/17/17/19 3/11/11/11 3/9/11/11 4/11/15/15 --output evidence/face-odd-cases.json
record companions "${audit[@]}" 4/13/14/16 4/14/14/15 --output evidence/q15-companions.json
record support python -B "$here/support3_middle.py" --cores evidence/cores.txt --q19-archive archives/four-cert-face19-ad13611bb617b2bf5d8894de3fdd968a5a6d0943.zip
record independent python -B "$here/support_inputs.py" check evidence
