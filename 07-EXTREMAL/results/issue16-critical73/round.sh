#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-critical73
u=07-EXTREMAL/results/issue16-uniform
export PYTHONPATH="$PWD/$u"
case "$1" in
  reductions|words)
    bash "$d/original-round.sh" "$@"
    trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
    command=(python -B "$d/k73_replay_companions.py" "$@")
    printf '%q ' "${command[@]}" > evidence/compare.command.txt
    printf '\n' >> evidence/compare.command.txt
    rc=0
    "${command[@]}" > evidence/compare.stdout 2> evidence/compare.stderr || rc=$?
    echo "$rc" > evidence/compare.exit.txt
    cat evidence/compare.stderr >&2
    test "$rc" -eq 0
    ;;
  joint)
    mkdir evidence
    git rev-parse HEAD > evidence/head.txt
    test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
    old=5cdfaceeb226b697b76fc6208d29ed79600a5cd1
    test "$(git -C frozen rev-parse HEAD)" = "$old"
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,checker-head.stdout,cadical-version.stdout} evidence/
    { python -V; node -v; gh --version; uname -a; } > evidence/versions.txt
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
    digest=$(python -c 'import json,sys;print(json.load(open(sys.argv[1]))["cases"][sys.argv[2]]["cnf_sha256"])' "$d/k73-replay-inputs.json" "$2")
    record original python -B "$d/k73_replay_archive.py" "$2"
    record frozen-encode env "PYTHONPATH=$PWD/frozen/$u" python -B "frozen/$d/k73_joint_cnf.py" --case "$2" --cnf frozen.cnf
    record corrected-encode python -B "$d/k73_joint_cnf.py" --case "$2" --cnf corrected.cnf
    record frozen-parse python -B "$d/verify_odd_dimacs.py" frozen.cnf --sha256 "$digest"
    record corrected-parse python -B "$d/verify_odd_dimacs.py" corrected.cnf --sha256 "$digest"
    record cmp-frozen cmp original.cnf frozen.cnf
    record cmp-corrected cmp original.cnf corrected.cnf
    record physical sha256sum original.cnf frozen.cnf corrected.cnf original.drat
    record check solver/bin/drat-trim corrected.cnf original.drat -t 3600
    record verdict python -c 'from pathlib import Path;import json,sys; p=Path("evidence"); c=json.load(open(sys.argv[1]))["cases"][sys.argv[2]]; a=json.loads((p/"original.stdout").read_bytes()); old=json.loads((p/"frozen-encode.stdout").read_bytes()); new=json.loads((p/"corrected-encode.stdout").read_bytes()); assert new["sha256"]==c["cnf_sha256"] and old["sha256"]==c["original_encoder_reported_sha256"] and old["sha256"]!=new["sha256"]; assert (old["variables"],old["clauses"])==(new["variables"],new["clauses"])==(c["variables"],c["clauses"]); hashes=[s.split()[0] for s in (p/"physical.stdout").read_text().splitlines()]; assert hashes==[c["cnf_sha256"]]*3+[a["proof_sha256"]]; assert b"s VERIFIED" in (p/"check.stdout").read_bytes(); print(json.dumps(dict(case=int(sys.argv[2]),head=(p/"head.txt").read_text().strip(),physical_cnf_sha256=hashes[0],uncompressed_drat_sha256=hashes[-1],original_zip_sha256=c["zip_sha256"],original_solver_exit=20,replay_exit=0,status="UNSAT")))' "$d/k73-replay-inputs.json" "$2"
    ;;
  *) exit 2 ;;
esac
