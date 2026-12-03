"""Reproduce the five short binary deletion-code cases with the archived inputs."""

import argparse
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys
from time import perf_counter


def load_verifier():
    path = Path(__file__).resolve().parent / "03-VERIFIER/independent/audit.py"
    spec = spec_from_file_location("deletion_code_audit", path)
    verifier = module_from_spec(spec)
    spec.loader.exec_module(verifier)
    return verifier


def read_metadata(verifier, n, t, size, entry):
    metadata_path = verifier.CERTIFICATES / f"proof_tree_{n}_{t}.json"
    data = json.loads(metadata_path.read_text(encoding="utf-8"))
    verifier.require(data["parameters"] == {"n": n, "t": t, "kept": n - t},
                     "certificate parameters differ")
    verifier.require((entry["n"], entry["t"], entry["target"]) == (n, t, size)
                     and data["claimed_optimum"] == size
                     and data["target_clique_size"] == size - 1,
                     "case size or search target differs")
    verifier.require(data["witness"] == entry["codewords"],
                     "codebook and certificate witnesses differ")
    return data


def quick_check(verifier, entry, n, t, size, metadata):
    verifier.witness(entry["codewords"], n, t, size)
    data = (verifier.CERTIFICATES / f"balls_{n}_{t}.bin").read_bytes()
    candidate = metadata["candidate_balls"]
    verifier.require(len(data) == candidate["bytes"]
                     and sha256(data).hexdigest() == candidate["sha256"],
                     "frozen candidate bytes differ")

    width = ((1 << (n - t)) + 7) // 8
    verifier.require(len(data) % width == 0, "partial candidate record")
    balls = [int.from_bytes(data[i:i + width], "little")
             for i in range(0, len(data), width)]
    verifier.require(all(0 < left < right for left, right in zip(balls, balls[1:])),
                     "candidate records are not strictly increasing")
    adjacency = verifier.graph(balls, n - t)
    count = len(adjacency)
    row_width = (count + 7) // 8
    digest = sha256()
    for row in adjacency:
        digest.update(row.to_bytes(row_width, "little"))
    return count, sum(row.bit_count() for row in adjacency) // 2, digest.hexdigest()


def verify_case(verifier, entry, n, t, size, full):
    metadata = read_metadata(verifier, n, t, size, entry)
    if full:
        result = verifier.audit(entry, n, t, size)
        values = result["vertices"], result["edges"], result["adjacency_sha256"]
    else:
        values = quick_check(verifier, entry, n, t, size, metadata)
    graph = metadata["graph"]
    verifier.require(values == (graph["vertices"], graph["edges"], graph["adjacency_sha256"]),
                     "graph counts or adjacency SHA-256 differ")
    return values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true",
                        help="regenerate the candidate universe and replay every selected tree")
    parser.add_argument("--case", nargs=2, type=int, metavar=("N", "T"),
                        help="verify a single archived case")
    args = parser.parse_args()
    started = perf_counter()
    verifier = load_verifier()
    entries = json.loads(verifier.CODEWORDS.read_text(encoding="utf-8"))["cases"]
    verifier.require(len(entries) == len(verifier.EXPECTED), "incorrect number of codebooks")
    cases = [(entry, n, t, size)
             for entry, (n, t, size) in zip(entries, verifier.EXPECTED)
             if args.case is None or tuple(args.case) == (n, t)]
    if not cases:
        parser.error("unsupported case")
    print("(n,t)  V  E  sha256(adjacency)  witness  clique-bound", flush=True)
    for case in cases:
        _, n, t, _ = case
        try:
            vertices, edges, digest = verify_case(verifier, *case, args.full)
        except (KeyError, OSError, ValueError) as error:
            parser.exit(1, f"({n},{t}) FAILED: {error}\n")
        bound = "clique-bound-ok" if args.full else "clique-bound-not-run"
        print(f"({n},{t})  {vertices}  {edges}  {digest}  witness-ok  {bound}", flush=True)
    print(f"elapsed {perf_counter() - started:.2f} s", file=sys.stderr)


if __name__ == "__main__":
    main()
