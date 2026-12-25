"""Unit tests for Tseitin Graph-Parity UNSAT & Ben-Sasson-Wigderson Width-Size Bound."""

import unittest

from p_vs_np_tseitin_bsw import (
    bsw_resolution_size_lower_bound,
    generate_tseitin_cnf,
    run_tseitin_bsw_suite,
)


class TestTseitinBSW(unittest.TestCase):
    def test_01_tseitin_odd_charge_unsat_and_even_control_sat(self):
        rep = run_tseitin_bsw_suite()
        self.assertTrue(rep["even_charge_k3_control_sat"])
        for g in rep["odd_charge_tseitin_unsat"]:
            self.assertTrue(g["odd_charge_sum"])
            self.assertFalse(g["satisfiable"])
        # DPLL nodes grow from K3 to K4
        nodes_k3 = rep["odd_charge_tseitin_unsat"][0]["dpll_nodes"]
        nodes_k4 = rep["odd_charge_tseitin_unsat"][2]["dpll_nodes"]
        self.assertLess(nodes_k3, nodes_k4)

    def test_02_bsw_width_size_bound_and_guards(self):
        self.assertEqual(bsw_resolution_size_lower_bound(50, 3, 3), 1.0)
        self.assertGreater(bsw_resolution_size_lower_bound(200, 3, 60), 2.5)
        with self.assertRaises(ValueError):
            generate_tseitin_cnf(3, [], [1, 0])
        with self.assertRaises(ValueError):
            bsw_resolution_size_lower_bound(0, 3, 10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
