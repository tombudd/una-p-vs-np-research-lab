# UNA P vs NP Research Lab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tombudd/una-p-vs-np-research-lab/blob/main/una_p_vs_np_research_lab.ipynb)

> **Authorship Provenance:** `EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA`  
> **Epistemic Status:** `EXACT_NP_VERIFIERS_KARP_REDUCTIONS_AND_FINITE_PHP_UNSAT_VERIFIED_WHILE_P_VS_NP_REMAINS_OPEN`

A self-contained, zero-dependency Python 3 standard-library and Lean 4 formal-verification research laboratory for the **P vs NP Problem** (Clay Millennium Prize Problem #2).

---

## Epistemic Boundary (Important)

- **This repository does NOT prove $\mathrm{P} \neq \mathrm{NP}$ or $\mathrm{P} = \mathrm{NP}$.**
- Exact polynomial-time NP verifiers, Karp reductions (3-Coloring $\to$ CNF), DPLL UNSAT scaling on Pigeonhole Principle $\mathrm{PHP}(n+1, n)$, and 6 Lean 4 theorems are verified while respecting the three formal proof barriers (Relativization 1975, Natural Proofs 1997, Algebrization 2009).

---

## Key Verified Results (4/4 Python Tests in `0.001s` · 6/6 Lean 4 Theorems)

| Benchmark | Result |
|---|---|
| **Pigeonhole UNSAT Scaling** | `PHP(3,2)`: 3 nodes $\to$ `PHP(4,3)`: 11 nodes $\to$ `PHP(5,4)`: 63 nodes (all UNSAT) |
| **Karp Reduction (3-Coloring $\to$ CNF)** | $K_3$ SAT (witness verified in 4 nodes); $K_4$ UNSAT (11 nodes) |
| **Lean 4 Proofs (`p_vs_np_sublemmas.lean`)** | **6/6 theorems kernel-verified** (zero `sorryAx`): `php_4_3_unsat`, `k4_not_3colorable`, `k3_is_3colorable`, `sat3_cube_unsat`, `sat3_witness_sound`, `sat3_verifier_linear_count` |

---

## Reproduction

```bash
python3 test_p_vs_np_research_lab.py
lean p_vs_np_sublemmas.lean
```
