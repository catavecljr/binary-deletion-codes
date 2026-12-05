"""Solve the upstream reader's edge-by-edge integer model with CP-SAT."""

import json
from hashlib import sha256

import ortools
from ortools.sat.python import cp_model

from verified_input import verified_input


def main():
    graph, words, edges, adjacency, verify_independent_set = verified_input()
    n = len(words)

    model = cp_model.CpModel()
    x = [model.new_bool_var(f"x_{i}") for i in range(n)]
    for u, v in edges:
        model.add(x[u] + x[v] <= 1)
    model.maximize(sum(x))
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.max_time_in_seconds = 30.0
    solver.parameters.log_search_progress = True
    status = solver.solve(model)
    result = {
        "ortools": ortools.__version__,
        "metis_sha256": sha256(graph.read_bytes()).hexdigest(),
        "binary_variables": len(model.proto.variables),
        "edge_constraints": len(model.proto.constraints),
        "status": solver.status_name(status),
        "wall_time": solver.wall_time,
    }
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        selected = [i for i, variable in enumerate(x) if solver.value(variable)]
        valid = verify_independent_set(selected, adjacency)
        if not valid or abs(solver.objective_value - len(selected)) > 1e-7:
            raise ValueError("invalid solver solution")
        result.update(max_primal=solver.objective_value, max_dual=solver.best_objective_bound,
                      selected_zero_based=selected, selected_binary=[words[i] for i in selected],
                      valid_in_upstream_parser=valid)
    print(json.dumps(result, indent=2))
    if status != cp_model.OPTIMAL or solver.objective_value != 7 or solver.best_objective_bound != 7:
        raise RuntimeError("CP-SAT did not certify the recorded optimum")


if __name__ == "__main__":
    main()
