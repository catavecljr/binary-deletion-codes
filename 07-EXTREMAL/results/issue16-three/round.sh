#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-three
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "${GITHUB_SHA:-$(git rev-parse HEAD)}"
{ python --version; g++ --version; node --version; uname -a; } > evidence/versions.txt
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
prepare)
    record receipts python -B "$dir/read_archives.py" "$dir/evidence/search-inputs.zip" history
    record anchors python -B "$dir/read_archives.py" "$dir/evidence/anchor-inputs.zip" history/47664586710 --anchors
    record rays node "$dir/core_rays.mjs" 10 evidence/rays --rays-only
    record burnside python -B "$dir/check_counts.py"
    record four-targets python -B "$dir/audit_targets.py" "$dir/evidence/pr18.zip" "$dir"
    record four-witness python -B "$dir/k4q29_witness.py"
    record nine-witness python -B "$dir/q9_witness.py"
    record classify python -B "$dir/unify.py" --root history --rays evidence/rays/rays.jsonl --four "$dir/necessary84.txt" --out evidence/baseline
    record targets python -B "$dir/refine.py" prepare --stage evidence
    record two-blocks python -B "$dir/parallel_blocks.py" evidence/baseline/unknown-q9.txt evidence/baseline/unknown-q12.txt evidence/baseline/unknown-q15.txt evidence/baseline/unknown-q36.txt
    mkdir -p evidence/raw-counts
    cp history/47662902449/15992757601/catalogs/*.tsv.json evidence/raw-counts/
    record masks python -B "$dir/prepare_box_catalog.py" --catalog-dir history/47662902449/15992757601/catalogs --out evidence/raw-boxes.txt
    record catalog-test-build g++ -std=c++17 -O3 "$dir/rank_boxes_catalog_smoke.cpp" -o /tmp/bd-catalog-test
    record catalog-test /tmp/bd-catalog-test evidence/raw-boxes.txt
    cat evidence/classify.stdout
    ;;
solver)
    mkdir -p evidence/bin
    record checker-head git -C checker-source rev-parse HEAD
    test "$(cat evidence/checker-head.stdout)" = 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
    record packages sudo apt-get -qq update
    record download apt-get download cadical
    record package-version dpkg-deb -f cadical_*.deb Version
    record unpack dpkg-deb -x cadical_*.deb /tmp/issue16-cadical
    cp /tmp/issue16-cadical/usr/bin/cadical evidence/bin/
    record checker-compile cc -O2 checker-source/drat-trim.c -lm -o evidence/bin/drat-trim
    record cadical-version evidence/bin/cadical --version
    record programs sha256sum checker-source/drat-trim.c cadical_*.deb evidence/bin/cadical evidence/bin/drat-trim
    record encode-fixtures python -B "$dir/check_endpoint_cnf.py"
    record case-fixtures python -B "$dir/experiment.py" --smoke --bin evidence/bin --out /tmp/issue16-cnf-fixtures
    cp -r /tmp/issue16-cnf-fixtures evidence/fixtures
    ;;
certify)
    chmod +x solver/bin/*
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    cp solver/{programs.stdout,cadical-version.stdout,package-version.stdout,checker-head.stdout} evidence/
    record replay python -B "$dir/endpoint_certificates.py" replay --stage stage --cuts cut-inputs --head "$GITHUB_SHA" --bin solver/bin --task "$PART" --raw proofs --out evidence
    cp evidence/{versions.txt,programs.stdout,cadical-version.stdout,package-version.stdout,checker-head.stdout,replay.command.txt,replay.exit.txt,replay.stdout,replay.stderr,queries.jsonl} proofs/
    (cd proofs && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
    cat evidence/replay.stdout
    ;;
certificate-combine)
    record receipts python -B "$dir/read_archives.py" "$dir/evidence/search-inputs.zip" evidence/inputs/history
    record anchors python -B "$dir/read_archives.py" "$dir/evidence/anchor-inputs.zip" evidence/inputs/history/47664586710 --anchors
    record certificates python -B "$dir/endpoint_certificates.py" combine --stage stage --cuts cut-inputs --current evidence/inputs/current --head "$GITHUB_SHA" --out evidence/inputs
    record summary python -B "$dir/unify.py" --root evidence/inputs --rays stage/rays/rays.jsonl --four "$dir/necessary84.txt" --out evidence/result
    record classified python -B "$dir/endpoint_certificates.py" check-summary --out evidence/result
    record nine-witness python -B "$dir/q9_witness.py"
    record cyclic-shifts python -B "$dir/q9_witness.py" --finite
    record four-witness python -B "$dir/k4q29_witness.py"
    record witnesses python -B "$dir/report_witnesses.py" stage/rays/rays.jsonl evidence/result evidence/inputs/current
    cat evidence/classified.stdout evidence/nine-witness.stdout evidence/four-witness.stdout
    ;;
catalog)
    mkdir -p evidence/cuts
    record build g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$dir/cut_catalog.cpp" -o /tmp/bd-cuts
    read -ra kinds < "stage/types-$SLACK.txt"
    extra=()
    if [[ "$SLACK" == 0 ]]; then extra=(--all); fi
    for kind in "${kinds[@]}"; do
        record "cut-$kind" /tmp/bd-cuts "$kind" "$SLACK" "evidence/cuts/$kind.tsv" "${extra[@]}"
    done
    record check python -B "$dir/check_cuts.py" evidence/cuts stage/raw-counts
    record masks python -B "$dir/prepare_box_catalog.py" --catalog-dir evidence/cuts --extra "$SLACK" --out evidence/tight.txt
    record packing python -B "$dir/pack_catalog.py" --profiles "stage/targets-$SLACK.txt" --catalog-dir evidence/cuts --out evidence/packing.jsonl --slack-max "$SLACK" --nodes 6000
    cat evidence/masks.stdout evidence/packing.stdout
    ;;
search)
    record build g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$dir/anchor_search.cpp" -o /tmp/bd-anchor
    record small python -B "$dir/test_anchor.py" /tmp/bd-anchor
    record box-build g++ -std=c++17 -O2 "$dir/rank_boxes_smoke.cpp" -o /tmp/bd-box-test
    record box-test /tmp/bd-box-test
    record cut-test-build g++ -std=c++17 -O2 "$dir/rank_boxes_cut_smoke.cpp" -o /tmp/bd-cut-test
    record cut-test /tmp/bd-cut-test
    record anchor python -B "$dir/refine.py" search --stage stage --head "$GITHUB_SHA" --cuts cut-inputs --task "$PART" --out evidence --solver /tmp/bd-anchor --budget 1800000000
    record four awk -v "p=$PART" '(NR-1)%24==p' "$dir/necessary84.txt"
    record anchor-four python -B "$dir/q9_search.py" --solver /tmp/bd-anchor --solver-option=--catalog --solver-option=stage/raw-boxes.txt --solver-option=--ordered-labels --cores evidence/four.stdout --out evidence/four --budget 25000000 --probe-count 0 --plain-count 0
    record q12 awk -v "p=$PART" '(NR-1)%24==p && NR<=384' stage/baseline/unknown-q12.txt
    record twelve python -B "$dir/q9_search.py" --solver /tmp/bd-anchor --solver-option=--catalog --solver-option=stage/raw-boxes.txt --solver-option=--ordered-labels --cores evidence/q12.stdout --out evidence/twelve --budget 12000000 --probe-count 0 --plain-count 0
    record larger awk -v "p=$PART" '(NR-1)%24==p && NR<=384' stage/baseline/unknown-q36.txt
    record tail python -B "$dir/q9_search.py" --solver /tmp/bd-anchor --solver-option=--rank-boxes --solver-option=--ordered-labels --cores evidence/larger.stdout --out evidence/tail --budget 1000000 --probe-count 0 --plain-count 0
    cat evidence/anchor.stdout evidence/anchor-four.stdout evidence/twelve.stdout evidence/tail.stdout
    ;;
combine)
    record receipts python -B "$dir/read_archives.py" "$dir/evidence/search-inputs.zip" evidence/inputs/history
    record anchors python -B "$dir/read_archives.py" "$dir/evidence/anchor-inputs.zip" evidence/inputs/history/47664586710 --anchors
    record verify-inputs python -B "$dir/refine.py" combine --current evidence/inputs/current --stage stage --cuts evidence/inputs/cuts --head "$GITHUB_SHA" --out evidence/inputs/partitions
    record summary python -B "$dir/unify.py" --root evidence/inputs --rays stage/rays/rays.jsonl --four "$dir/necessary84.txt" --out evidence/result
    record witnesses python -B "$dir/report_witnesses.py" stage/rays/rays.jsonl evidence/result evidence/inputs/current
    cat evidence/summary.stdout evidence/witnesses.stdout
    ;;
*) exit 2;;
esac
