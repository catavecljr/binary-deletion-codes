"""Record and validate kernel output on the hosted candidate checkout."""

import argparse
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys


CASES = {"BD01": (12, 3, 12), "BD02": (12, 4, 6), "BD03": (13, 4, 7),
         "BD04": (14, 5, 6), "BD05": (15, 5, 7)}
PREFIX = "BinaryDeletionFormalization"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def run(command, log, output):
    with (output / "commands.log").open("a") as receipt:
        print(f"$ {shlex.join(map(str, command))}", file=receipt, flush=True)
        with (output / log).open("wb") as raw:
            result = subprocess.run(command, stdout=raw, stderr=subprocess.STDOUT)
        print(f"exit={result.returncode} log={log}", file=receipt, flush=True)
    if result.returncode:
        print((output / log).read_text(errors="replace")[-8000:], file=sys.stderr)
    result.check_returncode()


def check_axioms(case, name, report):
    expected = {f"BinaryDeletion.{case}.{s}" for s in ("lowerBound", "noClique", "exactOptimum")}
    if case == "BD01":
        expected = {"BinaryDeletion.lower_12_3", "BinaryDeletion.isDeletionCode_iff_atMost",
                    "BinaryDeletion.BD01.checkTree_sound", "BinaryDeletion.BD01.TableProofs.modelValid",
                    "BinaryDeletion.BD01.rootBound", "BinaryDeletion.BD01.exactOptimum"}
    expected.add(name)
    found = set()
    for theorem, raw in re.findall(
        r"^'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)\s*$",
        report, re.MULTILINE,
    ):
        axioms = {a.strip() for a in raw.split(",") if a.strip()}
        if theorem in found or axioms - ALLOWED:
            raise ValueError(f"Invalid or duplicate axiom report: {theorem} {axioms}")
        found.add(theorem)
    if found != expected:
        raise ValueError(f"Axiom reports differ: {sorted(found ^ expected)}")


def bd05_proof_paths():
    modules = Path(PREFIX)
    search = (modules / "BD05Search.lean").read_text(encoding="utf-8")
    groups = [f"Search{i:05d}" for i in range(0, 1268, 8)]
    colours = [f"BD05RootColour{i}" for i in range(5)]
    imports = re.findall(r"^import BinaryDeletionFormalization\.BD05Proofs\.(Search\d+)$",
                         search, re.MULTILINE)
    if imports != groups or sorted(p.stem for p in (modules / "BD05Proofs").glob("Search*.lean")) != groups:
        raise ValueError("Expected 159 search groups with offsets 0..1264")
    root = re.search(r"def rootVertices : List Nat := \[([\d,\s]+)\]", search)
    vertices = []
    proofs = []
    for group in groups:
        shard = Path("BD05Proofs", group)
        source = (modules / shard.with_suffix(".lean")).read_text(encoding="utf-8")
        row = re.search(rf"def vertices{group[6:]} : List Nat := \[([\d,\s]+)\]", source)
        if row is None:
            raise ValueError(f"Missing vertex list in {group}")
        vertices.extend(int(v) for v in row[1].split(","))
        proofs.append(shard)
    if (not root or vertices != [int(v) for v in root[1].split(",")]
            or len(vertices) != 1268 or len(set(vertices)) != 1268):
        raise ValueError("Root branch sequence differs from concatenated groups")
    proofs.extend(map(Path, ["ResidualColourCover", "BD05Root", *colours, "BD05Search", "BD05Exact"]))
    return proofs


def bd05_inventory(output):
    with (output / "bd05-coverage.log").open("w") as log:
        for proof in bd05_proof_paths():
            ole = Path(".lake/build/lib/lean") / PREFIX / proof.with_suffix(".olean")
            if not ole.is_file() or not ole.stat().st_size:
                raise ValueError(f"Missing kernel object: {ole}")
            print(proof.as_posix(), ole.stat().st_size, file=log)
        print("159 search groups, 1268 distinct root branches, 5 root colours", file=log)


def audit(case, output, bundle):
    output.mkdir(parents=True, exist_ok=True)
    run(["git", "rev-parse", "HEAD"], "head.txt", output)
    run(["lean", "--version"], "lean-version.txt", output)
    run(["lake", "--version"], "lake-version.txt", output)
    run(["git", "rev-parse", "HEAD:05-LEAN/source/Lean-Formalization"], "lean-tree.txt", output)
    n, t, size = CASES[case]
    name = f"BinaryDeletion.{case}.maxCodeSize_{n}_{t}"
    expected_type = f"BinaryDeletion.maxCodeSize {n} {t} = {size}"
    probe = f"#check {name}\nexample : {expected_type} := {name}\n"
    entry = Path(f"{case}FinalAxiomAudit.lean")
    if case == "BD01":
        # The BD-01 helper assembles temporary oleans and looks up its driver by
        # this fixed filename. Keep the exact augmented driver in the artifact.
        if not bundle:
            raise ValueError("BD01 requires the verified shard bundle")
        original = entry.read_bytes()
        entry.write_bytes(original + b"\n" + probe.encode())
        try:
            (output / "driver.lean").write_bytes(entry.read_bytes())
            targets = ("BallDP", "BD01Compose", "Maximum", "M3_12")
            run(["lake", "build", *(f"{PREFIX}.{target}" for target in targets)], "build.log", output)
            replay = Path(os.environ["GITHUB_WORKSPACE"]) / "05-LEAN/BD-01/replay.py"
            run(["lake", "env", "python", "-B", "-u", str(replay), "audit", "--bundle", bundle],
                "axioms.log", output)
        finally:
            entry.write_bytes(original)
        lines = (output / "axioms.log").read_text().splitlines()
        (output / "type.log").write_text("\n".join(line for line in lines if line.startswith(name + " :")) + "\n")
    else:
        if Path(".lake/build").exists():
            # 'lake exe cache get' compiles only the upstream cache utility.
            if (Path(".lake/build/lib/lean") / PREFIX).exists():
                raise ValueError("Project kernel objects already present before clean build")
        target = f"{PREFIX}.{case}Exact"
        run(["lake", "--fail-fast", "build", target], "build.log", output)
        run(["lake", "env", "lean", entry.name], "axioms.log", output)
        driver = output / "driver.lean"
        driver.write_text(f"import {target}\n\n{probe}")
        run(["lake", "env", "lean", str(driver)], "type.log", output)
    if f"{name} : {expected_type}" not in (output / "type.log").read_text().splitlines():
        raise ValueError(f"Missing final type: {name} : {expected_type}")
    check_axioms(case, name, (output / "axioms.log").read_text())
    if case == "BD05":
        bd05_inventory(output)
    print((output / "type.log").read_text(), (output / "axioms.log").read_text(), sep="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CASES)
    parser.add_argument("output", type=Path)
    parser.add_argument("--bundle", type=Path)
    args = parser.parse_args()
    audit(args.case, args.output.resolve(), args.bundle)
