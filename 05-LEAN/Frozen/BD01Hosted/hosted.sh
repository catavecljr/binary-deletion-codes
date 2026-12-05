#!/usr/bin/env bash
set -euo pipefail
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
proof="$repo/05-LEAN/Frozen/BD01Hosted"
project="$repo/05-LEAN/source/Lean-Formalization"
frozen="$repo/03-VERIFIER/original/DC/certificate"
baseline=13f2aa36b5cafde4ed13be43c37e7df21061eb8e
export PATH="$HOME/.elan/bin:$PATH"

lake_python() {
  (cd "$project"; lake env python3 -B -u "$proof/$1" "${@:2}")
}

compile() {
  lake_python compile-stage.py BD01 2 "$@"
}

case "$1" in
  dependencies)
    cd "$project"
    cp .bootstrap/upstream-config/root-lakefile.lean lakefile.lean
    cp .bootstrap/upstream-config/root-git-manifest.json lake-manifest.json
    if ! command -v elan >/dev/null 2>&1; then
      curl --fail --silent --show-error --location --retry 3 \
        https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o "$RUNNER_TEMP/elan-init.sh"
      sh "$RUNNER_TEMP/elan-init.sh" -y --default-toolchain none
    fi
    elan toolchain install leanprover/lean4:v4.36.0
    lean --version
    lake exe cache get Mathlib.Data.Finset.Card Mathlib.Data.Finset.Image \
      Mathlib.Data.Finset.Lattice.Fold Mathlib.Data.Finset.Max \
      Mathlib.Data.Finset.Powerset Mathlib.Data.Fintype.Pi Mathlib.Data.List.OfFn
    mapfile -t project_modules < "$proof/project-modules.txt"
    lake build "${project_modules[@]}"
    ;;
  restore)
    cd "$project"
    cp .bootstrap/upstream-config/root-lakefile.lean lakefile.lean
    cp .bootstrap/upstream-config/root-git-manifest.json lake-manifest.json
    lean --version
    ;;
  prepare)
    compile FrozenFast:seq FrozenFastBound:seq FrozenFastDegree:seq LowBit:seq \
      FrozenWide:seq FrozenWideEval:seq FrozenWideBalanced:seq FrozenWideBalancedCorrect:seq \
      FrozenTranspose:seq
    # Ranked imports every generated table part, so build that entry last.
    head -n -1 "$proof/BD01-literals.txt" > "$proof/BD01-rank-parts.txt"
    compile rank-parts:parallel BD01Ranked:seq
    cp "$frozen/balls_12_3.bin" "$proof/BD01/balls.bin"
    cp "$frozen/no_clique_tree_12_3.bin" "$proof/BD01/tree.bin"
    python3 -B -u "$proof/partition-bd01.py"
    python3 -B "$proof/generate-bd01-root-audit.py"
    compile BD01RootAudit:seq
    python3 -B "$proof/generate-bd01-root-audit.py" --connect
    python3 -B "$proof/hosted-plan.py" --shards "$2"
    cd "$proof"
    tar --zstd -cf "$3" wide-bd01 plan BD01/tree.bin BD01RootAudit.lean ./*.olean
    ;;
  shard)
    id="$2"
    lake_python compile-bd01.py --balanced --workers 2 --memory 3400 --singleton-memory 4400 \
      --leaf-node-budget 180 --targets-file "$proof/plan/shard-$id.txt"
    cd "$proof/wide-bd01"
    find . -maxdepth 1 -type f -name '*.olean' -printf '%f\0' |
      tar --null --files-from=- --zstd -cf "$3"
    ;;
  pilot)
    lake_python compile-bd01.py --balanced --workers 2 --memory 3400 --singleton-memory 4400 \
      --leaf-node-budget 180 --targets-file "$proof/plan/pilot-$2.txt"
    ;;
  graph)
    compile coverage-base:seq coverage-blocks:parallel coverage-final:seq \
      graph-base:seq graph-blocks:parallel graph-final:seq degree-blocks:parallel degree-final:seq FastFixtures:seq
    out="$RUNNER_TEMP/bd01-inputs"
    mkdir -p "$out"
    lake_python run-lean.py --run BD01InputExport.lean "$out"
    cmp "$out/balls_12_3.bin" "$frozen/balls_12_3.bin"
    cmp "$out/no_clique_tree_12_3.bin" "$frozen/no_clique_tree_12_3.bin"
    sha256sum "$out/balls_12_3.bin" "$out/no_clique_tree_12_3.bin"
    # The freeze manifest covers the exact frozen tree, including its path set.
    # Keep later proof sources and Lake's dependency symlinks outside this check.
    snapshot="$(mktemp -d "$RUNNER_TEMP/bd01-freeze.XXXXXX")"
    curl --fail --silent --show-error --location --retry 3 --retry-all-errors \
      --connect-timeout 15 --max-time 180 \
      "https://codeload.github.com/$GITHUB_REPOSITORY/tar.gz/$baseline" \
      -o "$snapshot/frozen.tar.gz"
    mkdir "$snapshot/tree"
    tar -xzf "$snapshot/frozen.tar.gz" --strip-components=1 -C "$snapshot/tree"
    python3 -B "$snapshot/tree/00-FREEZE/verify_sha256.py"
    for input in balls_12_3.bin no_clique_tree_12_3.bin; do
      original="$snapshot/tree/03-VERIFIER/original/DC/certificate/$input"
      cmp "$out/$input" "$original"
      printf 'freeze=%s Lean export matches %s bytes=%s sha256=' "$baseline" "$input" "$(wc -c < "$original")"
      sha256sum "$original"
    done
    (cd "$repo"; python3 -B -u reproduce.py --full)
    cd "$proof"
    tar --zstd -cf "$2" FrozenBD01*.olean
    ;;
  final)
    cd "$proof"
    # After all child shards pass, only the top-level joins and theorem remain.
    lake_python compile-bd01.py --balanced --workers 2 --memory 3800 --singleton-memory 4800
    compile BD01FrozenExact:seq
    python3 -B "$proof/hosted-axioms.py" "$proof/logs/BD01/BD01FrozenExact.log"
    cp "$proof/logs/BD01/BD01FrozenExact.log" "$2"
    ;;
  *)
    echo "unknown stage" >&2
    exit 2
    ;;
esac
