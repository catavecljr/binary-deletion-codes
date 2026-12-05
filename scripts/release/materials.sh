#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C.UTF-8
out=$(realpath -m "${1:?provide a new external evidence directory}")
mkdir "$out"
tmp=$(mktemp -d)
candidate=$(git rev-parse HEAD)
test "$candidate" = "${CANDIDATE_SHA:-$candidate}"
printf '%s\n' "$candidate" > "$out/head.txt"
export SOURCE_DATE_EPOCH=$(git show -s --format=%ct HEAD)
export FORCE_SOURCE_DATE=1
export PYTHONDONTWRITEBYTECODE=1

run() {
  local name=$1 rc=0
  shift
  printf '[%s] ' "$name" >> "$out/commands.log"
  printf '%q ' "$@" >> "$out/commands.log"
  printf '\n' >> "$out/commands.log"
  "$@" >"$out/$name.stdout" 2>"$out/$name.stderr" || rc=$?
  printf '[%s] exit=%s\n' "$name" "$rc" | tee -a "$out/commands.log"
  if (( rc != 0 )); then tail -c 4096 "$out/$name.stderr" >&2; fi
  return "$rc"
}

frozen=13f2aa36b5cafde4ed13be43c37e7df21061eb8e
printf '%s\n' "$frozen" > "$out/frozen-commit.txt"
run linux uname -a
run python-version python3 --version
run frozen-input-identity git diff --exit-code "$frozen" "$candidate" -- \
    00-FREEZE 02-CONSTRUCTIONS/CODEWORDS.json 03-VERIFIER/original/DC/certificate
mkdir "$tmp/frozen"
run freeze-archive git archive -o "$tmp/freeze.tar" "$frozen"
run freeze-extract tar -xf "$tmp/freeze.tar" -C "$tmp/frozen"
run freeze-verify python3 -B "$tmp/frozen/00-FREEZE/verify_sha256.py"
run freeze-count grep -Fx 'PASS 173 payload files, SHA-256' "$out/freeze-verify.stdout"
run python-env python3 -m venv "$tmp/venv"
py="$tmp/venv/bin/python"
run install-pytest "$py" -m pip install pytest==8.3.5
run pytest "$py" -B -m pytest -q -p no:cacheprovider 03-VERIFIER/original/DC/verifier/test_verifier.py
run pytest-count grep -E '^5 passed(, [0-9]+ warnings?)? in [0-9.]+s$' "$out/pytest.stdout"
run replay "$py" -B 03-VERIFIER/independent/audit.py
run manuscript-check "$py" -B scripts/release/check-paper.py "$out/replay.stdout"

run apt-update sudo apt-get -q update
run install-paper-tools sudo apt-get -q -y --no-install-recommends install \
    pandoc texlive-xetex texlive-lang-chinese texlive-latex-extra texlive-fonts-recommended lmodern fonts-noto-cjk poppler-utils
run xecjk-style kpsewhich xeCJK.sty
run pandoc-version pandoc --version
run tex-version xelatex --version
cp paper/manuscript.md "$out/manuscript.md"
paper_args=(--from=markdown+tex_math_single_backslash --pdf-engine=xelatex --no-highlight
  -V documentclass=amsart -V "CJKmainfont=Noto Serif CJK SC" -V geometry:margin=22mm -V fontsize=10pt)
run paper-tex pandoc "${paper_args[@]}" --standalone --to=latex "$out/manuscript.md" -o "$out/manuscript.tex"
run paper pandoc "${paper_args[@]}" "$out/manuscript.md" -o "$out/manuscript.pdf"
run pdf-info pdfinfo "$out/manuscript.pdf"
run pdf-text pdftotext -layout "$out/manuscript.pdf" "$out/manuscript.txt"
run pdf-check "$py" -B scripts/release/check-paper.py "$out/replay.stdout" "$out/manuscript.txt"
cp paper/REPRODUCE.md "$out/REPRODUCE.md"

(cd "$out" && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
