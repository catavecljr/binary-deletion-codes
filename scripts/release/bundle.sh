#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
receipts=$(realpath "${1:?provide the downloaded artifacts directory}")
out=$(realpath -m "${2:?provide a new output directory}")
mkdir "$out"
candidate=$(git rev-parse HEAD)
test "$candidate" = "${CANDIDATE_SHA:-$candidate}"
epoch=$(git show -s --format=%ct HEAD)
tmp=$(mktemp -d)
mkdir "$tmp/evidence"

for name in candidate-materials candidate-BD{01..05}; do
  src="$receipts/$name"
  test "$(cat "$src/head.txt")" = "$candidate"
  (cd "$src" && sha256sum --check --strict SHA256SUMS)
  test -s "$src/commands.log"
  if [[ $name == candidate-materials ]]; then
    test -s "$src/manuscript.pdf"
    cmp "$src/manuscript.md" paper/manuscript.md
    python3 -B scripts/release/check-paper.py "$src/replay.stdout"
  else
    for log in type.log axioms.log build.log; do test -s "$src/$log"; done
  fi
  cp -r "$src" "$tmp/evidence/$name"
done

git archive --prefix=source/ --format=tar --output="$tmp/source.tar" "$candidate"
tar -xf "$tmp/source.tar" -C "$tmp"
cp reports/shift-20261203-1515/REPRODUCE.md "$tmp/"
printf '%s\n' "$candidate" > "$tmp/CANDIDATE_COMMIT"
(
  cd "$tmp"
  find source evidence REPRODUCE.md CANDIDATE_COMMIT -type f -print0 | sort -z | \
    xargs -0 sha256sum > FILES.sha256
  sha256sum --check --strict --quiet FILES.sha256
  tar --format=gnu --sort=name --mtime="@$epoch" --owner=0 --group=0 --numeric-owner \
    -cf - source evidence REPRODUCE.md CANDIDATE_COMMIT FILES.sha256 | \
    gzip -n > "$out/candidate-$candidate.tar.gz"
)
(cd "$out" && sha256sum "candidate-$candidate.tar.gz" > SHA256SUMS && sha256sum -c SHA256SUMS)
