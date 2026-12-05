# Public-graph replay for binary (8, 2)

Run these commands with the same Python interpreter from the directory containing `exact` and `graph`. Python 3.14.9 and python-lmdb 3.0.0 were used for the archived run.

```sh
python exact/verify.py
python -m pip install --target graph/_deps lmdb==3.0.0
python graph/replay.py
```

An existing environment with `lmdb` installed can skip the installation command. The first graph replay downloads the listed Git blobs over HTTPS and checks the Git blob ID of every file before use. Later runs verify the cached files. To inspect just the download and checks, run `python graph/fetch.py`.

The author’s n=8 converter sorts the LMDB keys, numbers the sorted keys starting at 1, and uses the same mapping for the neighbors. The review checks every entry in both directions of the mapping. For example, the LMDB key `10000000` is METIS vertex 129 and vertex 128 in the solver’s zero-based indexing. The comparison checks the absence of loops, repeated neighbors and asymmetric lists. It compares decoded METIS arcs with LMDB arcs and compares the undirected LMDB edge set with the independent enumeration. A mismatch prints its first missing or extra labeled edge.

The canonical edge digest is SHA-256 on ASCII decimal endpoint pairs ordered by increasing `(u,v)`, with `u<v`, one tab separator and one LF per edge. For this graph the digest is `5b2a17b5bacb9f0fb3552a33e24cbaab8261515bc2e9463e5a8294442844b850`. The solver input `graph/verified.graph` is a byte copy of the upstream converter output `graph_d_s2_n8_q2.metis`. Its text line endings depend on the platform. Both files and the generated mapping stay local.

The checked-in receipts give raw command output and numeric process exits. The following commands were run inside `graph` on the review machine.

| Command | Receipt |
| --- | --- |
| `python fetch.py` (empty cache) | [fetch-receipt.log](fetch-receipt.log) |
| `python -m pip --disable-pip-version-check install --target _deps --only-binary=:all: lmdb==3.0.0` | [install-receipt.log](install-receipt.log) |
| `python replay.py` | [replay-receipt.log](replay-receipt.log) |

The fetch manifest pins the graph, conversion and solver code to commit `885945f7f6747fca0e887d74fe1cde5ac23543b7` of Weindel and Heckel’s public repository. That revision has no repository-wide license file in its tree, and its project metadata declares no license. The review fetches the original files into the ignored `source/` directory. [Upstream tree at this revision](https://github.com/MLI-lab/DistributedFunSearch/tree/885945f7f6747fca0e887d74fe1cde5ac23543b7) · [Upstream project metadata](https://github.com/MLI-lab/DistributedFunSearch/blob/885945f7f6747fca0e887d74fe1cde5ac23543b7/pyproject.toml)
