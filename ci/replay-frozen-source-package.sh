#!/usr/bin/env bash
# Run from a checkout with the source ZIPs and frozen input commit available.
set -euo pipefail
case "${1:-}" in
  BD03)
    case_id=BD03
    instance=13_4
    archive_hash=7697a192238fa73a7e8a92fae55a885699aa63800d4d0faca21c42d69dbef394
    extra_targets=()
    ;;
  BD05)
    case_id=BD05
    instance=15_5
    archive_hash=7c1dce10e54d2e8259654a4b86b14e00cf7190daee1479c560ff7612f779f7a8
    extra_targets=(BinaryDeletionFormalization.Transpose64Data)
    ;;
  *) echo 'expected BD03 or BD05' >&2; exit 2 ;;
esac
repo=$(git rev-parse --show-toplevel)
cd "$repo"
receipts=${2:?provide a new receipt directory}
mkdir -p "$receipts"
receipts=$(realpath "$receipts")
temp=$(mktemp -d)
trap 'rm -rf -- "$temp"' EXIT
archive="$repo/05-LEAN/Frozen/SourcePackages/$case_id-frozen-byte-proof.zip"
frozen=13f2aa36b5cafde4ed13be43c37e7df21061eb8e
git rev-parse HEAD | tee "$receipts/checkout.sha"
run() {
  local label=$1 rc
  shift
  printf '%q ' "$@" >> "$receipts/commands.log"
  printf '\n' >> "$receipts/commands.log"
  set +e
  "$@" 2>&1 | tee "$receipts/$label.log"
  local statuses=("${PIPESTATUS[@]}")
  set -e
  rc=${statuses[0]}
  printf '%s\t%s\n' "$label" "$rc" >> "$receipts/exits.tsv"
  if (( statuses[1] != 0 )); then return "${statuses[1]}"; fi
  return "$rc"
}
printf '%s  %s\n' "$archive_hash" "$archive" > "$temp/archive.sha256"
run source-zip sha256sum --check "$temp/archive.sha256"
run extract unzip -q "$archive" -d "$temp/package"
cd "$temp/package"
run inner-sha256 sha256sum --check SHA256SUMS.txt
for name in "balls_$instance.bin" "no_clique_tree_$instance.bin"; do
  path="03-VERIFIER/original/DC/certificate/$name"
  git -C "$repo" cat-file blob "$frozen:$path" > "$temp/$name"
  run "frozen-$name" cmp "inputs/$name" "$temp/$name"
  run "checkout-$name" cmp "inputs/$name" "$repo/$path"
  wc -c "inputs/$name" >> "$receipts/input-bytes.txt"
  sha256sum "inputs/$name" >> "$receipts/input-sha256.txt"
done
cd leanproject
run toolchain elan toolchain install "$(cat lean-toolchain)"
run lean-version lean --version
run lake-version lake --version
run mathlib-cache lake exe cache get Mathlib.Algebra.Order.BigOperators.Group.Finset \
  Mathlib.Data.Finset.Card Mathlib.Data.Finset.Image Mathlib.Data.Finset.Lattice.Fold \
  Mathlib.Data.Finset.Max Mathlib.Data.Finset.Powerset Mathlib.Data.Fintype.Pi Mathlib.Data.List.OfFn
run library lake build BinaryDeletionFormalization.FrozenTree BinaryDeletionFormalization.FrozenBalls \
  BinaryDeletionFormalization.FrozenCoverage BinaryDeletionFormalization.FrozenDegree \
  BinaryDeletionFormalization.FrozenIncidence "${extra_targets[@]}" BinaryDeletionFormalization.Maximum \
  BinaryDeletionFormalization.Constructions BinaryDeletionFormalization.WitnessMasks
run fixtures lake env python3 -u "$repo/ci/run-frozen-package-fixtures.py" "$case_id" \
  "$temp/package" "$repo/05-LEAN/Frozen/SourcePackages"
run replay lake env python3 -u ../run-replay.py --workers 2
run audit python3 "$repo/ci/check-frozen-package-receipt.py" "$case_id" "$receipts/replay.log" \
  "$temp/package/receipts/${case_id}FrozenExact.log"
