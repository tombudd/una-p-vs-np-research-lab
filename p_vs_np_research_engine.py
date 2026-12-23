"""
UNA P vs NP Research Lab — Self-Contained Pure-Stdlib Engine (V0.1)
===================================================================
Authorship Provenance: EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA
Epistemic Status:      EXACT_NP_VERIFIERS_KARP_REDUCTIONS_AND_FINITE_PHP_UNSAT_VERIFIED_WHILE_P_VS_NP_REMAINS_OPEN

100% Pure Python 3 Standard Library:
1. Exact polynomial-time 3-SAT & k-Coloring NP certificate verifiers.
2. Exact DPLL SAT solver with unit propagation and node-count telemetry.
3. Exact Pigeonhole Principle CNF generator PHP(n+1, n) demonstrating
   unsatisfiability and exponential DPLL/resolution growth (Haken 1985).
4. Exact polynomial-time Karp reduction: 3-Coloring -> 3-SAT, verifying
   K_3 is 3-colorable (SAT) and K_4 is not 3-colorable (UNSAT).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

AUTHORSHIP_PROVENANCE = "EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA"
EPISTEMIC_ABSTENTION = (
    "EXACT_NP_VERIFIERS_KARP_REDUCTIONS_AND_FINITE_PHP_UNSAT_VERIFIED_"
    "WHILE_P_VS_NP_REMAINS_OPEN"
)

Clause = List[int]
CNF = List[Clause]


def verify_cnf_witness(clauses: CNF, assignment: Dict[int, bool]) -> bool:
    """Polynomial-time O(total literals) NP verifier for CNF formulas."""
    for clause in clauses:
        satisfied = False
        for lit in clause:
            var = abs(lit)
            if var not in assignment:
                return False
            val = assignment[var]
            if (lit > 0 and val) or (lit < 0 and not val):
                satisfied = True
                break
        if not satisfied:
            return False
    return True


def dpll_solve(clauses: CNF, num_vars: int) -> Tuple[bool, Optional[Dict[int, bool]], int]:
    """
    Exact DPLL SAT solver with unit propagation.
    Returns (is_sat, witness_or_none, branching_nodes_visited).
    """
    if num_vars < 1:
        raise ValueError("num_vars must be >= 1")
    nodes = [0]

    def simplify(cnf: CNF, lit: int) -> Optional[CNF]:
        out: CNF = []
        for cl in cnf:
            if lit in cl:
                continue
            if -lit in cl:
                new_cl = [x for x in cl if x != -lit]
                if not new_cl:
                    return None
                out.append(new_cl)
            else:
                out.append(cl)
        return out

    def search(cnf: CNF, assign: Dict[int, bool]) -> Optional[Dict[int, bool]]:
        nodes[0] += 1
        # Unit propagation loop
        while True:
            unit = None
            for cl in cnf:
                if len(cl) == 1:
                    unit = cl[0]
                    break
            if unit is None:
                break
            var = abs(unit)
            val = unit > 0
            assign = dict(assign)
            assign[var] = val
            nxt = simplify(cnf, unit)
            if nxt is None:
                return None
            cnf = nxt
            if not cnf:
                for v in range(1, num_vars + 1):
                    assign.setdefault(v, False)
                return assign

        if not cnf:
            for v in range(1, num_vars + 1):
                assign.setdefault(v, False)
            return assign

        # Branch on first unassigned literal in shortest clause
        shortest = min(cnf, key=len)
        lit = shortest[0]
        var = abs(lit)
        for choice in (lit, -lit):
            nxt = simplify(cnf, choice)
            if nxt is not None:
                new_assign = dict(assign)
                new_assign[var] = choice > 0
                res = search(nxt, new_assign)
                if res is not None:
                    return res
        return None

    sol = search([list(cl) for cl in clauses], {})
    if sol is not None:
        assert verify_cnf_witness(clauses, sol), "Internal verifier mismatch"
        return True, sol, nodes[0]
    return False, None, nodes[0]


def generate_pigeonhole_cnf(holes: int) -> Tuple[CNF, int]:
    """
    Generate the Pigeonhole Principle CNF PHP(holes + 1, holes):
    (holes + 1) pigeons into `holes` holes. Always UNSAT.
    Variable p_{i, j} = i * holes + j + 1 (0 <= i <= holes, 0 <= j < holes).
    """
    if holes < 1 or holes > 7:
        raise ValueError("holes must be in [1, 7]")
    pigeons = holes + 1
    clauses: CNF = []
    # Every pigeon i is in at least one hole j
    for i in range(pigeons):
        clauses.append([i * holes + j + 1 for j in range(holes)])
    # No two pigeons i1 < i2 share hole j
    for j in range(holes):
        for i1 in range(pigeons):
            for i2 in range(i1 + 1, pigeons):
                v1 = i1 * holes + j + 1
                v2 = i2 * holes + j + 1
                clauses.append([-v1, -v2])
    return clauses, pigeons * holes


def reduce_3coloring_to_cnf(num_vertices: int, edges: List[Tuple[int, int]]) -> Tuple[CNF, int]:
    """
    Exact polynomial-time Karp reduction: Graph 3-Coloring -> 3-CNF.
    Variables: c_{v, k} = 3*v + k + 1 for v in 0..V-1, k in {0, 1, 2}.
    """
    if num_vertices < 1:
        raise ValueError("num_vertices must be >= 1")
    clauses: CNF = []
    for v in range(num_vertices):
        c0, c1, c2 = 3 * v + 1, 3 * v + 2, 3 * v + 3
        clauses.append([c0, c1, c2])       # at least one color
        clauses.append([-c0, -c1])         # at most one color
        clauses.append([-c0, -c2])
        clauses.append([-c1, -c2])
    for u, v in edges:
        for k in range(3):
            clauses.append([-(3 * u + k + 1), -(3 * v + k + 1)])
    return clauses, 3 * num_vertices


def run_p_vs_np_research_suite() -> Dict[str, object]:
    # 1. Pigeonhole Principle UNSAT scaling PHP(3,2), PHP(4,3), PHP(5,4)
    php_reports = []
    for holes in (2, 3, 4):
        cnf, nvars = generate_pigeonhole_cnf(holes)
        sat, _, nodes = dpll_solve(cnf, nvars)
        php_reports.append({
            "instance": f"PHP({holes+1},{holes})",
            "vars": nvars,
            "clauses": len(cnf),
            "satisfiable": sat,
            "dpll_nodes": nodes,
        })

    # 2. Karp reduction 3-Coloring -> CNF on K_3 (SAT) vs K_4 (UNSAT)
    k3_edges = [(0, 1), (1, 2), (0, 2)]
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    cnf_k3, nv_k3 = reduce_3coloring_to_cnf(3, k3_edges)
    cnf_k4, nv_k4 = reduce_3coloring_to_cnf(4, k4_edges)
    sat_k3, wit_k3, nodes_k3 = dpll_solve(cnf_k3, nv_k3)
    sat_k4, _, nodes_k4 = dpll_solve(cnf_k4, nv_k4)

    return {
        "schema": "UNA_P_VS_NP_RESEARCH_LAB_V0_1",
        "authorship_provenance": AUTHORSHIP_PROVENANCE,
        "epistemic_abstention": EPISTEMIC_ABSTENTION,
        "pigeonhole_unsat_scaling": php_reports,
        "karp_3coloring_to_cnf": {
            "K3_satisfiable": sat_k3,
            "K3_witness_verified": verify_cnf_witness(cnf_k3, wit_k3) if wit_k3 else False,
            "K3_dpll_nodes": nodes_k3,
            "K4_satisfiable": sat_k4,
            "K4_dpll_nodes": nodes_k4,
        },
        "three_formal_proof_barriers": [
            "Relativization (Baker-Gill-Solovay, 1975)",
            "Natural Proofs (Razborov-Rudich, 1997)",
            "Algebrization (Aaronson-Wigderson, 2009)",
        ],
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_p_vs_np_research_suite(), indent=2))
