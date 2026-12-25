/-
  UNA P vs NP Research Lab — Tseitin Handshaking Parity UNSAT (Lean 4)
  Authorship Provenance: EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA
  Scope: Zero-sorry Lean 4 proofs of Tseitin K_3 odd-charge UNSAT and universal
         handshaking parity (the sum of vertex degrees is always even).
-/

namespace UnaPvsNPTseitin

/-- 1. Universal Handshaking Parity on K_3: sum of incident edge weights is always 2*(e01+e02+e12). -/
theorem k3_handshaking_sum_even (e01 e02 e12 : Int) :
    (e01 + e02) + (e01 + e12) + (e02 + e12) = 2 * (e01 + e02 + e12) := by
  omega

/-- 2. Exact Tseitin K_3 Odd-Charge Formula is UNSAT over all 2^3 = 8 Boolean assignments. -/
def tseitinK3Odd (e01 e02 e12 : Bool) : Bool :=
  (e01 != e02) && (e01 == e12) && (e02 == e12)

theorem tseitin_k3_odd_unsat : ∀ e01 e02 e12 : Bool, tseitinK3Odd e01 e02 e12 = false := by
  decide

/-- 3. Even-Charge Control on K_3 IS Satisfiable (e01 = true, e02 = false, e12 = false). -/
def tseitinK3Even (e01 e02 e12 : Bool) : Bool :=
  (e01 != e02) && (e01 != e12) && (e02 == e12)

theorem tseitin_k3_even_sat : tseitinK3Even true false false = true := by
  decide

#print axioms k3_handshaking_sum_even
#print axioms tseitin_k3_odd_unsat
#print axioms tseitin_k3_even_sat

end UnaPvsNPTseitin
