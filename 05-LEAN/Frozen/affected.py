"""Select hosted jobs affected by changed proof inputs and runner commands."""
import json
import re
import subprocess
import sys
from pathlib import PurePosixPath

all_jobs = "input tree balls graph bound replay coverage calibration kernel graph-cert coverage-full input-order incidence graph-full layer-chunks degrees".split()
deps = {
    "bind_bd04": "input replay calibration graph-cert kernel coverage-full input-order incidence graph-full layer-chunks degrees",
    "ExportBD04Inputs": "input replay calibration graph-cert kernel coverage-full input-order incidence graph-full layer-chunks degrees",
    "FrozenBalls": "balls bound replay coverage calibration coverage-full input-order",
    "FrozenGraph": "graph bound replay graph-cert incidence graph-full",
    "FrozenTree": "tree bound replay kernel layer-chunks",
    "FrozenBound": "bound",
    "FrozenBoundAudit": "bound",
    "FrozenBD04Run": "replay",
    "FrozenCoverage": "coverage calibration coverage-full input-order degrees",
    "generate_coverage": "calibration coverage-full input-order degrees",
    "check_coverage_shards": "coverage-full",
    "FrozenGraphCertificate": "graph-cert bound incidence graph-full degrees",
    "generate_graph_certificate": "graph-cert kernel incidence graph-full layer-chunks degrees",
    "FrozenBD04KernelReplay": "kernel",
    "FrozenNodeChunks": "layer-chunks",
    "generate_incidence_sample": "incidence graph-full",
    "FrozenIncidence": "incidence graph-full",
    "FrozenIncidenceTests": "incidence",
    "check_input_order": "input-order",
    "hosted_receipt": "layer-chunks degrees",
    "FrozenLayerChunks": "layer-chunks",
    "generate_layer_chunks": "layer-chunks",
    "check_layer_chunks": "layer-chunks",
    "FrozenDegree": "degrees",
    "check_degrees": "degrees",
    "degree_stage": "degrees",
    # The expensive joint replay uses a clean runner after the component jobs pass.
    # Its trigger is an explicit Git trailer on a push touching this workflow's paths.
    "FrozenBD04ExactReplay": "",
    "check_final_replay": "",
    "check_final_axioms": "",
    "check_full_graph": "graph-full",
    "FrozenInputOrder": "input-order",
    "FrozenDecodeBinding": "input-order",
}
fixtures = {"FrozenTreeTests":"tree","FrozenBallsTests":"balls","FrozenGraphTests":"graph",
            "FrozenCoverageTests":"coverage","FrozenGraphCertificateTests":"graph-cert"}


def show(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL).stdout.decode()


def commands(source):
    common, marker, rest = source.partition('case "${2:?component}" in\n')
    arms = re.findall(r"^  ([a-z|\-]+)\)(.*?);;", rest, flags=re.M | re.S)
    per_job = {job:body for names,body in arms for job in names.split("|")}
    return common if marker else source, per_job


def affected(before, after):
    if not before or set(before) == {"0"}:
        return all_jobs
    names = subprocess.check_output(["git","diff","--name-only","-z",before,after]).decode().split("\0")
    jobs = set()
    for path in filter(None, names):
        file = PurePosixPath(path)
        if path == ".github/workflows/frozen-bd04.yml":
            # Changes to toolchain installation, job environment or execution steps
            # invalidate every result. Matrix routing is tested by the changes job.
            old, new = (show(ref,path).partition("    timeout-minutes:")[2] for ref in (before,after))
            if not old or old != new:
                jobs.update(all_jobs)
        elif path == ".github/workflows/frozen-degree-shards.yml" or path.startswith(".github/actions/frozen-degree-env/"):
            jobs.add("degrees")
        elif path == "05-LEAN/Frozen/check.sh":
            (old, a), (new, b) = (commands(show(ref,path)) for ref in (before,after))
            if old != new or not a or not b:
                jobs.update(all_jobs)
            else:
                jobs.update(j for j in all_jobs if a.get(j) != b.get(j))
        elif path == "05-LEAN/Frozen/affected.py":
            # A standalone routing edit gets an entire integration run.
            if names == [path, ""]:
                jobs.update(all_jobs)
        elif path.startswith(("05-LEAN/source/","05-LEAN/Frozen/")) and file.suffix not in (".md",".log"):
            jobs.update(fixtures.get(file.stem, deps.get(file.stem, " ".join(all_jobs))).split())
    final = subprocess.check_output(["git", "show", "-s",
        "--format=%(trailers:key=Frozen-BD04-Final,valueonly)", after], text=True).splitlines()
    components = [j for j in all_jobs if j in jobs]
    if "verify" in final:
        components.append("final-replay")
    return components


if __name__ == "__main__":
    print(json.dumps(affected(*sys.argv[1:3])))
