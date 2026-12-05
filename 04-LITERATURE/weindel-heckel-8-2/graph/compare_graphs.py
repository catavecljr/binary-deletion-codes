"""Compare labeled LMDB adjacency, author METIS rows and independent edges."""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "_deps"))
import lmdb

BASE = "graph_d_s2_n8_q2"
DB = HERE / "source" / "src" / "graphs" / "deletion" / "binary" / "s2" / (BASE + ".lmdb")


def require(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def read_lmdb():
    adjacency = {}
    with lmdb.open(str(DB), readonly=True, lock=False) as env, env.begin() as tx:
        for key, raw_value in tx.cursor():
            word = key.decode("ascii")
            require(len(word) == 8 and set(word) <= {"0", "1"}, f"Invalid key {word!r}")
            neighbors = json.loads(raw_value)
            require(isinstance(neighbors, list), f"Expect adjacency list for {word}")
            require(len(neighbors) == len(set(neighbors)), f"Repeated neighbor of {word}")
            adjacency[word] = set(neighbors)
    require(set(adjacency) == {format(i, "08b") for i in range(256)}, "Unexpected node labels")
    directed = set()
    for word, neighbors in adjacency.items():
        for nb in neighbors:
            require(nb != word and nb in adjacency and word in adjacency[nb],
                    f"Loop, missing endpoint or reverse edge: {word} -> {nb}")
            directed.add((int(word, 2), int(nb, 2)))
    return directed


def read_mapping():
    mapping = json.loads((HERE / (BASE + ".mapping")).read_text())
    int_to_str = {int(k): v for k, v in mapping["int_to_str"].items()}
    labels = {i + 1: format(i, "08b") for i in range(256)}
    require(labels == int_to_str, "METIS ID to label mismatch")
    require({v: k for k, v in labels.items()} == mapping["str_to_int"], "Inverse label mapping mismatch")
    return int_to_str


def read_metis(mapping):
    data = (HERE / (BASE + ".metis")).read_bytes()
    require(data == (HERE / "verified.graph").read_bytes(), "Solver input copy changed")
    header, *rows = data.decode("ascii").splitlines()
    declared_nodes, declared_edges = map(int, header.split())
    require(len(mapping) == declared_nodes == len(rows), "METIS node count mismatch")
    arcs = set()
    for node, row in enumerate(rows, 1):
        neighbors = list(map(int, row.split()))
        require(len(neighbors) == len(set(neighbors)), f"Duplicate neighbor in METIS row {node}")
        for nb in neighbors:
            arcs.add((int(mapping[node], 2), int(mapping[nb], 2)))
    require(len(arcs) == 2 * declared_edges, "METIS edge count mismatch")
    return arcs


def compare(expected, actual, label):
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    def first(items):
        return None if not items else tuple(format(i, "08b") for i in items[0])
    print(label, "missing", len(missing), "extra", len(extra),
          "first_missing", first(missing), "first_extra", first(extra))
    require(not missing and not extra, f"{label} mismatched edges (see preceding line)")


def main():
    directed = read_lmdb()
    mapping = read_mapping()
    print(f"python={sys.version.split()[0]} lmdb={lmdb.__version__}")
    print(f"lmdb_keys={len(mapping)} directed_neighbors={len(directed)} loops=0 duplicates=0 asymmetric=0")
    for ident in (1, 2, 129, 256):
        print(f"metis={ident} LMDB_key={mapping[ident]} zero_based={int(mapping[ident], 2)}")
    compare(directed, read_metis(mapping), "LMDB vs METIS directed pairs")
    edges = {(u, v) for u, v in directed if u < v}
    canon = b"".join(f"{u}\t{v}\n".encode("ascii") for u, v in sorted(edges))
    (HERE / "lmdb_edges.tsv").write_bytes(canon)
    print(f"undirected_edges={len(edges)} sha256(sorted u<TAB>v<LF>)={hashlib.sha256(canon).hexdigest()}")
    exact = (HERE.parent / "exact" / "edges.tsv").read_bytes()
    independent = set()
    for line in exact.splitlines():
        u, v = map(int, line.split(b"\t"))
        require(0 <= u < v < 256 and (u, v) not in independent, f"Bad independent edge: {line}")
        independent.add((u, v))
    compare(independent, edges, "independent vs LMDB undirected edges")
    print(f"independent_edges={len(independent)} source_bytes_sha256={hashlib.sha256(exact).hexdigest()}")
    print(f"canonical_files_bytewise_equal={canon == exact}")
    require(canon == exact, "Canonical edge encodings differ")


if __name__ == "__main__":
    main()
