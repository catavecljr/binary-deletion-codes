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
  plan)
    record plan python -B "$d/residual.py" plan
    python -c 'import json; a=json.load(open("evidence/selection.json")); print("tasks="+json.dumps(a["probes"]))' >> "$GITHUB_OUTPUT"
    ;;
  joint)
    for x in inputs solver; do (cd "$x" && sha256sum --quiet -c SHA256SUMS); test "$(cat "$x/head.txt")" = "$GITHUB_SHA"; done
    chmod +x solver/bin/*
    cp solver/{programs.stdout,checker-head.stdout,cadical-version.stdout} evidence/
    cp "inputs/$2.jsonl" evidence/core.jsonl
    echo "$2" > evidence/tag.txt
    prefix=${2#*-}
    if [[ "$2" = 5416-0-5-1-2 ]]; then
        record archive gh api repos/catavecljr/binary-deletion-codes/actions/artifacts/16093755139/zip
        mv evidence/archive.stdout original.zip
        record read python -B "$d/residual.py" original
        record unpack gzip -d instance.cnf.gz proof.drat.gz
        record proof sha256sum -c evidence/prior-proof-hash.stdout
        cp evidence/prior-{solve.exit.txt,encode.stdout} .
        cp prior-solve.exit.txt evidence/solve.exit.txt
        cp prior-encode.stdout evidence/encode.stdout
        record regenerate env PYTHONHASHSEED=212 python -B "$d/extension_joint.py" --prefix "$prefix" --cores evidence/core.jsonl --case 0 --mode full --cnf regenerated.cnf
        record compare cmp instance.cnf regenerated.cnf
        dg=$(jq -er .sha256 evidence/encode.stdout)
        record parse python -B "$d/verify_odd_dimacs.py" instance.cnf --sha256 "$dg"
        rc=20
        limit=16900
    else
        limit=8700
    record encode python -B "$d/ordered_joint.py" --prefix "$prefix" --cores evidence/core.jsonl --case 0 --mode full --cnf instance.cnf
    record regenerate env PYTHONHASHSEED=212 python -B "$d/ordered_joint.py" --prefix "$prefix" --cores evidence/core.jsonl --case 0 --mode full --cnf regenerated.cnf
    record compare cmp instance.cnf regenerated.cnf
    dg=$(jq -er .sha256 evidence/encode.stdout)
    record parse python -B "$d/verify_odd_dimacs.py" instance.cnf --sha256 "$dg"
    rc=0
    record solve solver/bin/cadical -t 6600 instance.cnf proof.drat || rc=$?
    fi
    case "$rc" in
      10) record model python -B "$d/verify_odd_dimacs.py" instance.cnf --sha256 "$dg" --model evidence/solve.stdout
          result=RELAXATION_SAT ;;
      20) vrc=0
          record check solver/bin/drat-trim instance.cnf proof.drat -t "$limit" || vrc=$?
          if [[ "$vrc" = 0 ]] && tr -d '\r' < evidence/check.stdout | grep -Fx 's VERIFIED' > evidence/verdict.stdout; then
              result=UNSAT
          else
              result=PROOF_NOT_VERIFIED
          fi ;;
      0|124) result=UNKNOWN ;;
      *) exit "$rc" ;;
    esac
    record physical sha256sum instance.cnf
    gzip -cn instance.cnf > evidence/instance.cnf.gz
    if [[ -f proof.drat && "$rc" = 20 && "$2" != 5416-0-5-1-2 ]]; then
        record proof-hash sha256sum proof.drat
        gzip -cn -1 proof.drat > evidence/proof.drat.gz
    fi
    jq -n --arg head "$GITHUB_SHA" --arg tag "$2" --arg status "$result" --arg cnf "$dg" --argjson solver_exit "$rc" '{head:$head,tag:$tag,status:$status,physical_cnf:$cnf,solver_exit:$solver_exit}' > evidence/result.json
    mkdir brief
    cp evidence/{head.txt,result.json,encode.stdout,solve.exit.txt} brief/
    if [[ "$result" == UNSAT ]]; then cp evidence/{check.exit.txt,verdict.stdout} brief/; fi
    ;;
  *) exit 2 ;;
esac
