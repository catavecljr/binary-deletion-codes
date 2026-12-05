#!/usr/bin/env bash
set -euo pipefail
repo="$(git rev-parse --show-toplevel)"
proof="$repo/05-LEAN/Frozen/BD01Hosted"
project="$repo/05-LEAN/source/Lean-Formalization"
receipt="$RUNNER_TEMP/receipt"
export PATH="$HOME/.elan/bin:$PATH"
mkdir -p "$receipt"
git rev-parse HEAD > "$receipt/tested-sha.txt"
test "$(cat "$receipt/tested-sha.txt")" = "$GITHUB_SHA"

record() {
  local name="$1" status
  shift
  printf 'cd %q && ' "$PWD" >> "$receipt/commands.log"
  printf '%q ' "$@" >> "$receipt/commands.log"
  printf '\n' >> "$receipt/commands.log"
  set +e
  "$@" 2>&1 | tee "$receipt/$name.log"
  status=${PIPESTATUS[0]}
  set -e
  printf '%s exit=%s\n' "$name" "$status" | tee -a "$receipt/commands.log"
  return "$status"
}

record restore bash "$proof/hosted.sh" restore
cd "$project"
record version lean --version
grep -F 'version 4.36.0' "$receipt/version.log"
case "$1" in
  graph)
    trap 'if [[ -d "$proof/logs/BD01" ]]; then cp -r "$proof/logs/BD01" "$receipt/graph-modules"; fi' EXIT
    record graph bash -x "$proof/hosted.sh" graph "$RUNNER_TEMP/graph.tar.zst"
    ;;
  shard)
    cp "$proof/plan/shard-$2.txt" "$receipt/targets.txt"
    trap 'if [[ -d "$proof/logs/BD01-partition" ]]; then tar --zstd -cf "$receipt/module-logs.tar.zst" -C "$proof/logs" BD01-partition; fi' EXIT
    record shard bash -x "$proof/hosted.sh" shard "$2" "$RUNNER_TEMP/objects.tar.zst"
    ;;
  mutations)
    case "$2" in
      original|truncated|trailing) tests=("$2") ;;
      early) tests=(illegal-root-tag wrong-root-leaf wrong-child-leaf missing-required-child valid-zero-tag) ;;
      *) exit 2 ;;
    esac
    input="$repo/03-VERIFIER/original/DC/certificate/no_clique_tree_12_3.bin"
    printf '%s  %s\n' '9413e72ddf4bf5a0f8e9a0bcbbde3a5ce75dbfd91c390423ab6b4fc5afa74100' "$input" |
      sha256sum --check | tee "$receipt/frozen-input.txt"
    for test_case in "${tests[@]}"; do
      record "$test_case" lake env python3 -B -u "$proof/run-lean.py" --run \
        BD01MutationCheck.lean "$input" "$test_case"
    done
    ;;
  close)
    record collect python3 -B "$proof/collect-hosted.py" "$RUNNER_TEMP/verified"
    record close lake env python3 -B -u "$proof/diagnose-close.py" "$receipt"
    ;;
  *) exit 2 ;;
esac
