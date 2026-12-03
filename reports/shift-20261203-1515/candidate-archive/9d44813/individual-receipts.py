"""Verify the six original GitHub artifacts against the candidate and prior archive."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import pymupdf


HEAD = "9d44813b46f8a043afc9858f045692a8ceb630f4"
FROZEN = "13f2aa36b5cafde4ed13be43c37e7df21061eb8e"
RECORDS = "8f35bc92bc2bf5002cc2cc5c5395d442b7557265"
BASE = "reports/shift-20261203-1515"
RUN = 47084728435
API = "repos/catavecljr/binary-deletion-codes/actions"
CASES = [(12, 3, 12, 1990243), (12, 4, 6, 75), (13, 4, 7, 9548),
         (14, 5, 6, 48), (15, 5, 7, 2668)]


def check(ok, label):
    if not ok:
        raise ValueError(label)


def git(*args):
    return subprocess.check_output(["git", *args])


def blob(sha, path):
    return git("cat-file", "blob", sha + ":" + path)


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", f"{API}/{path}"]))


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def manifest(raw):
    pairs = [s.split("  ", 1) for s in raw.decode().splitlines()]
    hashes = {n.removeprefix("./"): h for h, n in pairs}
    check(len(hashes) == len(pairs), "duplicate manifest entry")
    return hashes


def frozen_files():
    mf = "00-FREEZE/SHA256SUMS.txt"
    hashes = manifest(blob(FROZEN, mf))
    names = git("ls-tree", "-r", "-z", "--name-only", FROZEN).decode().rstrip("\0").split("\0")
    check(set(names) == set(hashes) | {mf} and len(hashes) == 173, "frozen file inventory")
    paths = list(hashes)
    spec = "".join(f"{FROZEN}:{p}\n" for p in paths).encode()
    stream = subprocess.run(["git", "cat-file", "--batch"], input=spec, capture_output=True, check=True).stdout
    at = 0
    for path in paths:
        sep = stream.index(b"\n", at)
        _, kind, n = stream[at:sep].split()
        at = sep + 1
        check(kind == b"blob" and digest(stream[at:at+int(n)]) == hashes[path], path)
        at += int(n) + 1
    check(at == len(stream), "batch receipt")
    git("diff", "--exit-code", FROZEN, HEAD, "--", "00-FREEZE",
        "02-CONSTRUCTIONS/CODEWORDS.json", "03-VERIFIER/original/DC/certificate")


def material(data):
    check(data["frozen-commit.txt"].decode().strip() == FROZEN, "frozen SHA")
    check(b"PASS 173 payload files, SHA-256" in data["freeze-verify.stdout"], "freeze runner")
    check(b"5 passed" in data["pytest.stdout"], "pytest receipt")
    frozen_files()
    report = json.loads(data["replay.stdout"])
    check([(r["n"], r["t"], r["exact_computational_optimum"], r["proof_nodes"]) for r in report] == CASES,
          "five cases and node counts")
    for r in report:
        n, t = r["n"], r["t"]
        path = "03-VERIFIER/original/DC/certificate/"
        case = json.loads(blob(FROZEN, path + f"case_{n}_{t}.json"))["cases"][0]
        check(digest(blob(FROZEN, path + f"balls_{n}_{t}.bin")) == r["candidate_sha256"], "balls digest")
        check(digest(blob(FROZEN, path + f"no_clique_tree_{n}_{t}.bin")) == r["tree_sha256"], "tree digest")
        graph = case["candidate_graph"]
        check(graph["adjacency_sha256"] == r["adjacency_sha256"] and graph["vertices"] == r["vertices"]
              and graph["edges"] == r["edges"] and sorted(case["witness"]) == sorted(r["witness"]["words"]),
              "graph/witness")
    check(data["manuscript.md"] == blob(HEAD, "paper/manuscript.md"), "candidate manuscript")
    with pymupdf.open(stream=data["manuscript.pdf"], filetype="pdf") as pdf:
        pages = len(pdf)
        text = "\n".join(p.get_text() for p in pdf)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "paper").mkdir()
        (root / "paper/manuscript.md").write_bytes(data["manuscript.md"])
        (root / "receipt.json").write_bytes(data["replay.stdout"])
        (root / "pdf.txt").write_text(text, encoding="utf-8")
        (root / "check-paper.py").write_bytes(blob(HEAD, "scripts/release/check-paper.py"))
        checked = subprocess.check_output([sys.executable, "-X", "utf8", "-B", "check-paper.py",
                                          "receipt.json", "pdf.txt"], cwd=root)
    check(checked.decode().splitlines() == data["pdf-check.stdout"].decode().splitlines(), "PDF replay audit")
    return {"frozen_blobs_hashed": 173, "unit_tests_passed_in_CI": 5, "cases": CASES,
            "PDF_pages": pages, "PDF_sha256": digest(data["manuscript.pdf"]),
            "manuscript_sha256": digest(data["manuscript.md"]), "rendered_PDF_recheck": checked.decode().splitlines()}


def main(directory):
    metadata = api(f"runs/{RUN}")
    check(metadata["head_sha"] == HEAD, "workflow SHA")
    paths = [".github/workflows", "ci", "scripts/release", "00-FREEZE", "01-THEOREMS",
             "02-CONSTRUCTIONS", "03-VERIFIER", "05-LEAN/source", "05-LEAN/BD-01", "paper"]
    git("diff", "--exit-code", HEAD, RECORDS, "--", *paths)
    artifacts = api(f"runs/{RUN}/artifacts?per_page=100")["artifacts"]
    jobs = api(f"runs/{RUN}/jobs?per_page=100")["jobs"]
    names = [f"BD0{i}" for i in range(1, 6)] + ["materials"]
    report = {"run": RUN, "candidate": HEAD, "frozen": FROZEN, "prior_receipts_commit": RECORDS,
              "unchanged_input_paths_at_prior_receipts_commit": paths, "artifacts": {}}
    for i, case in enumerate(names):
        name = "candidate-" + case
        art, = [a for a in artifacts if a["name"] == name]
        jobname = {"BD01": "bd01 / audit", "materials": "python-paper / materials"}.get(case, "Kernel and axioms / " + case)
        job, = [j for j in jobs if j["name"] == jobname]
        check(job["head_sha"] == HEAD and job["conclusion"] == "success", jobname)
        zipfile = directory / (name + ".zip")
        buf = zipfile.read_bytes()
        check(art["workflow_run"]["head_sha"] == HEAD and art["digest"] == "sha256:" + digest(buf)
              and len(buf) == art["size_in_bytes"], name + " raw ZIP")
        with ZipFile(zipfile) as z:
            files = z.namelist()
            check(len(set(files)) == len(files) and all(re.fullmatch(r"[\w.-]+", f) for f in files), name)
            data = {n: z.read(n) for n in files}
        hashes = manifest(data["SHA256SUMS"])
        check(hashes == {n: digest(v) for n, v in data.items() if n != "SHA256SUMS"}, name + " contents")
        check(data["head.txt"].decode().strip() == HEAD, name + " head")
        commands = data["commands.log"].decode().splitlines()
        exits = [int(c) for c in re.findall(r"\bexit=(-?\d+)", "\n".join(commands))]
        check(len(commands) == 2 * len(exits) and exits and not any(exits), name + " exit codes")
        item = {"job_id": job["id"], "job_url": job["html_url"], "artifact_id": art["id"],
                "ZIP_sha256": digest(buf), "ZIP_bytes": len(buf), "member_count": len(files),
                "manifested_payload_count": len(hashes), "successful_commands": len(exits),
                "prior_tracked_files_byte_equal": []}
        report["artifacts"][name] = item
        if case == "materials":
            prefix = BASE + "/candidate-materials/9d44813/"
            tracked = git("ls-tree", "--name-only", RECORDS + ":" + prefix.rstrip("/")).decode().splitlines()
            for n in tracked:
                member = "SHA256SUMS" if n == "artifact.SHA256SUMS" else n
                if member in data:
                    check(blob(RECORDS, prefix + n) == data[member], n)
                    item["prior_tracked_files_byte_equal"].append(n)
            item.update(material(data))
        else:
            typ = data["type.log"].decode().strip()
            n, t, m, _ = CASES[i]
            thm = f"BinaryDeletion.{case}.maxCodeSize_{n}_{t}"
            check(typ == f"{thm} : BinaryDeletion.maxCodeSize {n} {t} = {m}", thm)
            prefix = "05-LEAN/source/Lean-Formalization"
            tree = git("rev-parse", HEAD + ":" + prefix).decode().strip()
            check(data["lean-tree.txt"].decode().strip() == tree, name + " Lean Git tree")
            raw = data["axioms.log"].decode()
            axioms = re.findall(r"^'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)\s*$",
                                raw, re.M)
            audit_source = blob(HEAD, f"{prefix}/{case}FinalAxiomAudit.lean").decode()
            probe = f"#check {thm}\nexample : BinaryDeletion.maxCodeSize {n} {t} = {m} := {thm}\n"
            driver = (audit_source + "\n" if case == "BD01" else
                      f"import BinaryDeletionFormalization.{case}Exact\n\n") + probe
            check(data["driver.lean"] == driver.encode(), name + " exact type driver")
            expected = re.findall(r"^#print axioms ([\w.]+)$", audit_source, re.M)
            check([k for k, _ in axioms] == expected and thm in expected, name + " audit source")
            check(all(set(a.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"} if a else True
                      for _, a in axioms), name + " axiom allowlist")
            item.update(type=typ, Lean_tree=tree, final_axioms=dict(axioms)[thm], audited_names=expected)
            if case != "BD01":
                prefix = f"{BASE}/candidate-lean/9d44813/{case}/"
                for n in sorted(data):
                    check(blob(RECORDS, prefix + n) == data[n], prefix + n)
                    item["prior_tracked_files_byte_equal"].append(n)
    return report


if __name__ == "__main__":
    result = main(Path(sys.argv[1]))
    print(json.dumps(result, ensure_ascii=False, indent=2))
