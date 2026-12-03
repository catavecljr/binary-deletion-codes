
"""Restore a disposable Lean worktree from the locked private freeze material."""
import argparse
from hashlib import file_digest
import json
from pathlib import Path
import shutil
import tarfile
from tempfile import TemporaryDirectory
from urllib.request import urlopen

SOURCE = Path(__file__).resolve().parent / "source/Lean-Formalization"


def restore(destination, archive_directory):
    if destination.exists():
        raise SystemExit(f"Destination must be new: {destination}")
    shutil.copytree(SOURCE, destination, ignore=shutil.ignore_patterns(".bootstrap"))
    bootstrap = SOURCE / ".bootstrap"
    dependencies = json.loads((bootstrap / "restored-source-checksums.json").read_text(encoding="utf-8"))
    packages = destination / ".lake/packages"
    for dependency in dependencies:
        name = dependency["package"]
        archive = archive_directory / Path(dependency["archive"]).name
        if not archive.is_file():
            slug = dependency["repository"].removeprefix("https://github.com/").removesuffix(".git")
            url = f"https://codeload.github.com/{slug}/tar.gz/{dependency['revision']}"
            with urlopen(url, timeout=120) as response, archive.open("xb") as stream:
                shutil.copyfileobj(response, stream)
        with archive.open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != dependency["archive_sha256"]:
                raise ValueError(f"Corrupt archive: {archive}")
        with tarfile.open(archive) as tar:
            top = tar.getmembers()[0].name.split("/")[0]
            package = packages / name
            package.mkdir(parents=True)
            for entry in tar:
                prefix, _, relative = entry.name.partition("/")
                if prefix != top:
                    raise ValueError(f"Unexpected archive root: {entry.name}")
                if relative:
                    entry.name = relative
                    tar.extract(entry, package, filter="data")
        shutil.copytree(bootstrap / "package-config" / name, package, dirs_exist_ok=True)
        print(f"{name} {dependency['revision']}")
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--archives", type=Path, help="Read the exact pinned archives from this existing directory")
    args = parser.parse_args()
    if args.archives is None:
        with TemporaryDirectory(prefix="lean-dependency-archives-") as archives:
            print(restore(args.destination.resolve(), Path(archives)))
    else:
        print(restore(args.destination.resolve(), args.archives.resolve()))
