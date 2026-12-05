"""Load the pinned upstream reader and check every model edge before solving."""

from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
READER = ROOT / "graph/source/analysis/baselines/lower_bounds/gurobi_mis.py"
READER_SHA256 = "81b3efcbbe250737131348efd272c2fc8a2eb22639c87be5fccca1c6c0c4e3cc"


def verified_input():
    if sha256(READER.read_bytes()).hexdigest() != READER_SHA256:
        raise ValueError("Gurobi reader SHA-256 differs from the pinned upstream blob")
    spec = importlib.util.spec_from_file_location("upstream_gurobi_mis", READER)
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)

    graph = ROOT / "graph/verified.graph"
    n, edges, adjacency = reader.load_metis_graph(os.path.relpath(graph))
    mapping = json.loads((ROOT / "graph/graph_d_s2_n8_q2.mapping").read_text())
    words = [mapping["int_to_str"][str(i + 1)] for i in range(n)]
    if words != [format(i, "08b") for i in range(256)]:
        raise ValueError("METIS ID mapping differs from the expected binary word order")
    independent_edges = {
        tuple(map(int, line.split()))
        for line in (ROOT / "exact/edges.tsv").read_text().splitlines()
    }
    if len(edges) != 17183 or len(set(edges)) != len(edges) or set(edges) != independent_edges:
        raise ValueError("upstream parser edge list differs from independent enumeration")
    if {(u, v) for u in adjacency for v in adjacency[u]} != independent_edges | {
        (v, u) for u, v in independent_edges
    }:
        raise ValueError("asymmetric METIS adjacency")
    return graph, words, edges, adjacency, reader.verify_independent_set
