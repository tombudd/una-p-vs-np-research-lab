"""Unit tests for the UNA P vs NP Research Lab (V0.1)."""

import unittest

from p_vs_np_research_engine import (
    dpll_solve,
    generate_pigeonhole_cnf,
    reduce_3coloring_to_cnf,
    run_p_vs_np_research_suite,
    verify_cnf_witness,
)


class TestPvsNPResearchLab(unittest.TestCase):
    def test_01_pigeonhole_unsat_and_exponential_growth(self):
        nodes = []
        for holes in (2, 3, 4):
            cnf, nvars = generate_pigeonhole_cnf(holes)
            sat, wit, n_nodes = dpll_solve(cnf, nvars)
            self.assertFalse(sat)
            self.assertIsNone(wit)
            nodes.append(n_nodes)
        # DPLL search tree grows strictly with n
        self.assertLess(nodes[0], nodes[1])
        self.assertLess(nodes[1], nodes[2])

    def test_02_karp_3coloring_reduction_k3_vs_k4(self):
        cnf_k3, nv_k3 = reduce_3coloring_to_cnf(3, [(0, 1), (1, 2), (0, 2)])
        sat_k3, wit_k3, _ = dpll_solve(cnf_k3, nv_k3)
        self.assertTrue(sat_k3)
        self.assertTrue(verify_cnf_witness(cnf_k3, wit_k3))

        cnf_k4, nv_k4 = reduce_3coloring_to_cnf(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])
        sat_k4, wit_k4, _ = dpll_solve(cnf_k4, nv_k4)
        self.assertFalse(sat_k4)
        self.assertIsNone(wit_k4)

    def test_03_verifier_rejects_bad_witness(self):
        cnf = [[1, 2], [-1, -2], [1, -2]]
        self.assertTrue(verify_cnf_witness(cnf, {1: True, 2: False}))
        self.assertFalse(verify_cnf_witness(cnf, {1: True, 2: True}))
        self.assertFalse(verify_cnf_witness(cnf, {1: True}))  # missing var

    def test_04_fail_closed_guards_and_suite_contract(self):
        with self.assertRaises(ValueError):
            dpll_solve([[1]], 0)
        with self.assertRaises(ValueError):
            generate_pigeonhole_cnf(0)
        with self.assertRaises(ValueError):
            reduce_3coloring_to_cnf(0, [])
        report = run_p_vs_np_research_suite()
        self.assertEqual(report["authorship_provenance"], "EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA")
        self.assertIn("REMAINS_OPEN", report["epistemic_abstention"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
