"""Audit the upstream METIS reader, then solve the same integer feasible set."""

import itertools
import json
import os
import platform
from hashlib import sha256

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix

from verified_input import verified_input


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def main():
    metis, words, edges, adj, verify_independent_set = verified_input()
    n = len(words)
    edge_set = set(edges)

    # Each row groups words containing the same length-six subsequence.
    incidence = np.zeros((64, n), dtype=np.float64)
    for vertex, word in enumerate(words):
        for positions in itertools.combinations(range(8), 6):
            output = "".join(word[k] for k in positions)
            incidence[int(output, 2), vertex] = 1.0
    implied_edges = set()
    for row in incidence:
        implied_edges.update(itertools.combinations(np.flatnonzero(row).tolist(), 2))
    require(implied_edges == edge_set, "packing rows imply different conflict edges")

    result = milp(
        -np.ones(n), integrality=np.ones(n), bounds=Bounds(0, 1),
        constraints=LinearConstraint(csc_matrix(incidence), -np.inf, 1),
        options={"disp": True, "mip_rel_gap": 0, "time_limit": 45},
    )
    require(result.status == 0 and result.success, str(result.message))
    selected = np.flatnonzero(result.x > 0.5).tolist()
    require(verify_independent_set(selected, adj), "conflict in incumbent")
    require(abs(-result.fun - len(selected)) < 1e-7, "incorrect incumbent size")
    require(abs(result.mip_dual_bound - result.fun) < 1e-7, "nonzero final gap")
    require(len(selected) == 7, "HiGHS returned a different optimum")
    print(json.dumps({
        "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "metis_sha256": sha256(metis.read_bytes()).hexdigest(),
        "vertices": n, "parsed_unique_edges": len(edge_set),
        "packing_rows": len(incidence),
        "packing_implied_edge_symmetric_difference": len(implied_edges ^ edge_set),
        "status": result.status, "message": result.message, "max_primal": -result.fun,
        "max_dual": -result.mip_dual_bound, "gap": result.mip_gap,
        "valid_in_upstream_parser": True, "selected_zero_based": selected,
        "selected_binary": [words[i] for i in selected],
    }, indent=2))


if __name__ == "__main__":
    main()
