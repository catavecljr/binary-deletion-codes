"""Check a frozen proof ZIP, then expose its physical CNF and DRAT for independent replay."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from zipfile import ZipFile


def digest(stream):
    return hashlib.file_digest(stream, "sha256").hexdigest()


def restore(case, receipt, archive, fresh, directory):
    source = receipt["cases"][str(case)]
    with archive.open("rb") as stream:
        assert digest(stream) == source["zip_sha256"]
    with ZipFile(archive) as package:
        manifest = {}
        for line in package.read("SHA256SUMS").decode().splitlines():
            checksum, member = line.split(maxsplit=1)
            member = member.removeprefix("./")
            assert member not in manifest
            manifest[member] = checksum
        assert len(package.namelist()) == len(manifest) + 1
        assert set(package.namelist()) == set(manifest) | {"SHA256SUMS"}
        for member, checksum in manifest.items():
            with package.open(member) as stream:
                assert digest(stream) == checksum
        assert package.read("head.txt").decode().strip() == source["head"]
        assert int(package.read("solver.exit.txt")) == 20
        expected = b"s TIMEOUT" if case == 93 else b"s VERIFIED"
        assert expected in package.read("check.stdout") and int(package.read("check.exit.txt")) == 0
        physical = {}
        for name in ("instance.cnf", "proof.drat"):
            zipped = name + ".gz" in manifest
            with package.open(name + (".gz" if zipped else "")) as stream, (directory/name).open("wb") as out:
                if zipped:
                    with gzip.GzipFile(fileobj=stream) as decoded:
                        shutil.copyfileobj(decoded, out, 1 << 20)
                else:
                    shutil.copyfileobj(stream, out, 1 << 20)
            with (directory/name).open("rb") as stream:
                physical[name] = digest(stream)
    with fresh.open("rb") as stream:
        assert physical["instance.cnf"] == digest(stream) == source["physical_cnf"]
    if case == 93:
        assert physical["proof.drat"] == receipt["replay93"]["fields"]["proof"]
    subprocess.run(["cmp", str(fresh), str(directory/"instance.cnf")], check=True)
    return dict(case=case, source=source, physical=physical, source_solver_exit=20)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("case", type=int)
    cli.add_argument("archive", type=Path)
    cli.add_argument("fresh", type=Path)
    cli.add_argument("directory", type=Path)
    args = cli.parse_args()
    frozen = json.loads(Path(__file__).with_name("originals.json").read_bytes())
    print(json.dumps(restore(args.case, frozen, args.archive, args.fresh, args.directory), sort_keys=True))
