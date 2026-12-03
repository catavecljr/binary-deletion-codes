
"""Create or verify a SHA-256 manifest for the frozen worktree."""
import argparse
from hashlib import file_digest
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "00-FREEZE/SHA256SUMS.txt"


def payload_paths(root):
    result = []
    for directory, subdirs, filenames in os.walk(root):
        base = Path(directory)
        if base == root and ".git" in subdirs:
            subdirs.remove(".git")
        for name in filenames:
            path = base / name
            relative = path.relative_to(root).as_posix()
            if relative in (".git", MANIFEST):
                continue
            if path.is_symlink() or "\n" in relative or "\r" in relative:
                raise ValueError(f"Unsupported payload path: {relative!r}")
            result.append(relative)
    return sorted(result)


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def entries(root):
    return {path: digest(root / path) for path in payload_paths(root)}


def read_manifest(data):
    hashes = {}
    for line in data.decode("utf-8").splitlines():
        digest_text, separator, path = line.partition("  ")
        if not separator or re.fullmatch(r"[0-9a-f]{64}", digest_text) is None or path in hashes:
            raise ValueError(f"Malformed or duplicate manifest entry: {line}")
        hashes[path] = digest_text
    if list(hashes) != sorted(hashes):
        raise ValueError("Manifest paths are not sorted")
    return hashes


def verify(root):
    expected = read_manifest((root / MANIFEST).read_bytes())
    actual = entries(root)
    for name in sorted(expected.keys() - actual.keys()):
        print(f"MISSING {name}")
    for name in sorted(actual.keys() - expected.keys()):
        print(f"UNLISTED {name}")
    for name in sorted(expected.keys() & actual.keys()):
        if expected[name] != actual[name]:
            print(f"CHANGED {name}")
    if actual != expected:
        raise SystemExit(1)
    print(f"PASS {len(actual)} payload files, SHA-256")
    return expected


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        content = "".join(f"{digest_text}  {path}\n" for path, digest_text in entries(ROOT).items())
        (ROOT / MANIFEST).write_bytes(content.encode("utf-8"))
    verify(ROOT)

