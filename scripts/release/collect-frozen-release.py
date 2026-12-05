"""Collect one unified, SHA-bound frozen candidate run on a GitHub-hosted runner.

Run after the four reusable workflows complete. Requires gh, git, and GH_TOKEN
with contents:read and actions:read. No publishing or repository writes.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile


def require(ok, message):
    if not ok:
        raise ValueError(message)


def one(items, description):
    require(len(items) == 1, f"expected one {description}, found {len(items)}")
    return items[0]


@dataclass
class Target:
    job: str
    steps: tuple
    artifact: str = ""
    headfile: str = ""


def targets():
    joint = "Joint frozen file replay on the same checked commit"
    bd02 = ("Run ./.github/actions/frozen-bd02",)
    yield Target("prepare", ("Generate and check independent branch sources",))
    for pilot in range(4):
        yield Target(f"pilot ({pilot})", ("Calibrate complete kernel subtrees",))
    yield Target("graph", ("Bind the original files, graph, ranking, and independent replay",),
                 "candidate-bd01-graph-{sha}-{attempt}", "tested-sha.txt")
    for i in range(96):
        yield Target(f"replay ({i})", ("Kernel-check the assigned root branches",),
                     f"candidate-bd01-shard-{i}-{{sha}}-{{attempt}}", "tested-sha.txt")
    for mode in ["original", "truncated", "trailing", "early"]:
        yield Target(f"mutations ({mode})", ("Replay candidate bytes and check the expected result",),
                     f"candidate-bd01-mutations-{mode}-{{sha}}-{{attempt}}", "tested-sha.txt")
    close = ("Close the original 1,990,243 bytes and audit the axioms",)
    yield Target("close", close, "candidate-bd01-close-{sha}-{attempt}", "tested-sha.txt")
    yield Target("close", close, "bd01-frozen-exact", "tested-sha.txt")
    for stage in ["basis", "input", "tree", *[f"graph-{i}" for i in range(8)], "final"]:
        name = stage if stage in ("basis", "final") else f"proof ({stage})"
        yield Target(name, bd02, f"bd02-receipts-{stage}-{{attempt}}", "identity.log")
    yield Target("calibrate", ("Run bash 05-LEAN/Frozen/degree_stage.sh calibrate",))
    for i in range(8):
        yield Target(f"shard ({i})", (f"Run bash 05-LEAN/Frozen/degree_stage.sh shard {i}",))
    yield Target("assemble", (joint,), "frozen-BD04-final-replay-{attempt}", "head.log")
    yield Target("bd04-replay", ("Run cardinality and colour-cutoff fixtures",
                                  "Replay the frozen positive control and mutations"),
                 "frozen-BD04-controls-{sha}-{attempt}", "replay/head.log")
    for case in ["BD03", "BD05"]:
        yield Target(f"Replay frozen {case}", ("Replay package and verify the kernel declarations",),
                     f"frozen-{case}-receipts-{{attempt}}", "checkout.sha")
    yield Target("materials", ("Reproduce the frozen computation and render the paper",),
                 "candidate-materials", "head.txt")


def select_job(jobs, target, sha):
    # A skipped step is still present in REST, and must fail the conclusion check.
    matches = [j for j in jobs if j["name"].split(" / ")[-1] == target.job
               and all(any(s["name"] == step for s in j["steps"]) for step in target.steps)]
    require(matches, f"missing job/steps: {target}")
    latest = max(j["run_attempt"] for j in matches)
    job = one([j for j in matches if j["run_attempt"] == latest], target.job)
    require(job["head_sha"] == sha and job["status"] == "completed" and job["conclusion"] == "success",
            f"job failed or checkout differs: {job['html_url']}")
    for step in target.steps:
        item = one([s for s in job["steps"] if s["name"] == step], step)
        require(item["conclusion"] == "success", f"step did not execute successfully: {step}")
    return job


def api(path, field=None):
    if field is None:
        return json.loads(subprocess.check_output(["gh", "api", path]))
    pages = json.loads(subprocess.check_output(["gh", "api", "--paginate", "--slurp", path]))
    return [item for page in pages for item in page[field]]


def digest(path):
    with path.open("rb") as f:
        return file_digest(f, "sha256").hexdigest()


def read(z, name):
    data = z.read(name)
    require(data, f"empty {z.filename}:{name}")
    return data.decode("utf-8-sig").replace("\r\n", "\n")


def final_type(z, log, case):
    n, t, target, optimum, count = {
        "BD01": (12, 3, 11, 12, 1990243), "BD02": (12, 4, 5, 6, 75),
        "BD03": (13, 4, 6, 7, 9548), "BD04": (14, 5, 5, 6, 48),
        "BD05": (15, 5, 6, 7, 2668),
    }[case]
    text = read(z, log)
    ns = "BinaryDeletion.Frozen." + case + "."
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    for theorem in ["frozenFileCertificate", "noBallCliqueFromFrozenBytes", "maxCodeSizeFromFrozenBytes"]:
        lines = re.findall(r"^'" + re.escape(ns + theorem) + r"' depends on axioms:\s*\[([^\]]*)\]\s*$",
                           text, re.MULTILINE)
        axioms = set(one(lines, theorem).split(", "))
        require(axioms <= allowed and "" not in axioms, f"{case} unexpected axioms: {axioms}")
    for theorem, typ in [("noBallCliqueFromFrozenBytes", f"NoBallClique {n} {t} {target}"),
                         ("maxCodeSizeFromFrozenBytes", f"maxCodeSize {n} {t} = {optimum}")]:
        require(re.search(r"^" + re.escape(ns + theorem) + r"\s*:\s*(?:BinaryDeletion\.)?"
                          + re.escape(typ) + r"\s*$", text, re.MULTILINE), f"{case} missing {typ}")
    cert = text.split(ns + "frozenFileCertificate :", 1)
    require(len(cert) == 2 and re.search(r"=\s*some\s+" + str(count) + r"\b",
                                         cert[1].split("depends on axioms", 1)[0]),
            f"{case}: missing exact consumption {count}")


def inspect_receipt(z, spec, name, job, sha, run_id):
    names = z.namelist()
    require(len(names) == len(set(names)), f"duplicate names in {name}")
    identity = read(z, spec.headfile).strip()
    if spec.headfile == "identity.log":
        attrs = dict(line.split("=", 1) for line in identity.splitlines())
        stage = name.removeprefix("bd02-receipts-").rsplit("-", 1)[0]
        require(all(attrs.get(k) == v for k, v in {
            "checkout": sha, "GITHUB_SHA": sha, "run_id": str(run_id),
            "attempt": str(job["run_attempt"]), "stage": stage}.items()), f"bad identity in {name}")
    else:
        require(identity == sha, f"unexpected checkout in {name}: {identity}")

    if name.startswith("candidate-bd01-"):
        cmd = read(z, "commands.log").splitlines()
        if name.startswith("candidate-bd01-shard-"):
            stages = ["shard"]
            read(z, "targets.txt")
        elif name.startswith("candidate-bd01-close-"):
            stages = ["collect", "close"]
        elif name.startswith("candidate-bd01-graph-"):
            stages = ["graph"]
        elif name.startswith("candidate-bd01-mutations-early-"):
            stages = ["illegal-root-tag", "wrong-root-leaf", "wrong-child-leaf",
                      "missing-required-child", "valid-zero-tag"]
        else:
            stages = [name.split("-")[3]]
        for stage in stages:
            require(f"{stage} exit=0" in cmd, f"{name}: missing {stage} exit")
            read(z, stage + ".log")
    elif name == "bd01-frozen-exact":
        final_type(z, "BD01FrozenExact.log", "BD01")
        require(json.loads(read(z, "BD01FrozenExact.json"))["returncode"] == 0, "BD01 proof exit")
        read(z, "axioms.log")
    elif name.startswith("bd02-receipts-final-"):
        final_type(z, "final.log", "BD02")
        require("exit=0 log=final-audit.log" in read(z, "commands.log"), "missing BD02 audit exit")
    elif name.startswith("frozen-BD04-final"):
        final_type(z, "final.log", "BD04")
        require("exit=0 log=final-axioms.log" in read(z, "commands.log"), "missing BD04 audit exit")
    elif name.startswith("frozen-BD04-controls-"):
        require(read(z, "tree/head.log").strip() == sha, "wrong BD04 fixture SHA")
        require("exit=0 log=full-replay.log" in read(z, "replay/commands.log"), "BD04 mutation exit")
    elif name.startswith(("frozen-BD03-", "frozen-BD05-")):
        final_type(z, "audit.log", name.split("-")[1])
        exits = dict(line.split("\t") for line in read(z, "exits.tsv").splitlines())
        require({"audit", "fixtures", "replay"} <= exits.keys() and set(exits.values()) == {"0"}, name)
        read(z, "fixtures.log")
    elif name == "candidate-materials":
        hashed = set()
        for line in read(z, "SHA256SUMS").splitlines():
            h, path = line.split("  ", 1)
            path = path.removeprefix("./")
            require(path not in hashed and sha256(z.read(path)).hexdigest() == h, f"bad {path}")
            hashed.add(path)
        require(hashed == {n for n in names if not n.endswith("/") and n != "SHA256SUMS"},
                "incomplete materials manifest")
        require(z.read("manuscript.pdf").startswith(b"%PDF-"), "invalid candidate PDF")
        commands = read(z, "commands.log")
        for phase in ["freeze-count", "pytest-count", "replay", "manuscript-check", "pdf-check"]:
            require(f"[{phase}] exit=0" in commands.splitlines(), f"missing materials exit: {phase}")


def receive(args, item, evidence):
    spec, job, art = item
    name = art["name"]
    path = evidence / (name + ".zip")
    with path.open("xb") as f:
        subprocess.run(["gh", "api", f"repos/{args.repo}/actions/artifacts/{art['id']}/zip"],
                       stdout=f, check=True)
    require(path.stat().st_size == art["size_in_bytes"] and "sha256:" + digest(path) == art["digest"],
            f"download digest/size mismatch: {name}")
    with ZipFile(path) as z:
        inspect_receipt(z, spec, name, job, args.sha, args.run)
        if name == "candidate-materials":
            (evidence.parent / "manuscript.pdf").write_bytes(z.read("manuscript.pdf"))
            (evidence.parent / "manuscript.md").write_bytes(z.read("manuscript.md"))


def assemble(content, args):
    indexed = sorted(p for p in content.rglob("*") if p.is_file())
    hashes = [(digest(p), p.relative_to(content).as_posix()) for p in indexed]
    manifest = content / "FILES.sha256"
    manifest.write_text("".join(f"{h}  {name}\n" for h, name in hashes), encoding="utf-8")
    filename = f"binary-deletion-codes-frozen-{args.sha}.zip"
    final = args.output / filename
    # Write and verify off the distribution path before publishing the two files.
    staged = content.parent / filename
    with ZipFile(staged, "w", compression=ZIP_DEFLATED, allowZip64=True) as z:
        for p in [*indexed, manifest]:
            z.write(p, p.relative_to(content).as_posix(), ZIP_STORED if p.suffix == ".zip" else ZIP_DEFLATED)
    with ZipFile(staged) as z:
        stored = read(z, "FILES.sha256").splitlines()
        names = {n for n in z.namelist() if n != "FILES.sha256"}
        require(len(names) == len(stored) and len(z.namelist()) == len(names) + 1, "manifest coverage")
        for line in stored:
            expected, member = line.split("  ", 1)
            names.remove(member)
            with z.open(member) as f:
                require(file_digest(f, "sha256").hexdigest() == expected, member)
        require(not names, "unlisted payload")
    args.output.mkdir(parents=True, exist_ok=False)
    expected = digest(staged)
    shutil.move(staged, final)
    require(digest(final) == expected, "published ZIP differs from verified bytes")
    (args.output / "SHA256SUMS.txt").write_text(f"{expected}  {filename}\n", encoding="ascii")
    print(f"{expected}  {filename}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--run", required=True, type=int)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    require(re.fullmatch("[a-f0-9]{40}", args.sha), "use the full lowercase candidate SHA")
    require(subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip() == args.sha,
            "packager must check out the candidate")
    url = f"repos/{args.repo}/actions/runs/{args.run}"
    run = api(url)
    require(run["head_sha"] == args.sha and run["repository"]["full_name"] == args.repo, "wrong run")
    active = (str(run["id"]) == os.environ.get("GITHUB_RUN_ID") and run["status"] == "in_progress")
    require(active or (run["status"] == "completed" and run["conclusion"] == "success"),
            "run must have succeeded, or collection must be its dependent job")
    jobs = api(url + "/jobs?filter=all&per_page=100", "jobs")
    artifacts = api(url + "/artifacts?per_page=100", "artifacts")
    required_jobs = {}
    downloads = []
    for spec in targets():
        job = select_job(jobs, spec, args.sha)
        required_jobs[job["id"]] = job
        if not spec.artifact:
            continue
        name = spec.artifact.format(sha=args.sha, attempt=job["run_attempt"])
        art = one([a for a in artifacts if a["name"] == name and not a["expired"]], name)
        origin = art["workflow_run"]
        require(origin["id"] == args.run and origin["head_sha"] == args.sha, f"artifact candidate: {name}")
        require(job["started_at"] <= art["created_at"] <= job["completed_at"], f"artifact attempt: {name}")
        require(re.fullmatch("sha256:[0-9a-f]{64}", art["digest"] or ""), f"no digest: {name}")
        downloads.append((spec, job, art))

    with tempfile.TemporaryDirectory() as temp:
        content = Path(temp) / "bundle"
        evidence = content / "receipts"
        evidence.mkdir(parents=True)
        with ThreadPoolExecutor(max_workers=5) as pool:
            list(pool.map(lambda item: receive(args, item, evidence), downloads))
        index = {"candidate": args.sha, "repository": args.repo, "run": run["html_url"],
                 "run_attempt": run["run_attempt"],
                 "jobs": list(required_jobs.values()),
                 "artifacts": [dict(artifact=a["id"], name=a["name"], digest=a["digest"],
                                    size=a["size_in_bytes"], job=j["id"], attempt=j["run_attempt"])
                               for _, j, a in downloads]}
        (content / "evidence-index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
        (content / "CANDIDATE_COMMIT").write_text(args.sha + "\n", encoding="ascii")
        source = content / "candidate-source.zip"
        subprocess.run(["git", "archive", "--format=zip", "-o", str(source), args.sha], check=True)
        with ZipFile(source) as z:
            require(z.comment.decode() == args.sha, "source archive is not bound to candidate")
            require(z.read("paper/manuscript.md") == (content / "manuscript.md").read_bytes(),
                    "PDF job built a different manuscript source")
        assemble(content, args)


if __name__ == "__main__":
    main()
