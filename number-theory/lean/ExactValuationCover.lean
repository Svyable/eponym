import Mathlib

/-!
# Finite rational-weight core of the exact valuation covering theorem

Candidate Lean implementation of the abstract finite game in
`number-theory/exact-valuation-covering.md`. This does not formalize the
polynomial lifting, CRT realization or analytic theorem. Compilation and
axiom audit have not been run in this session.
-/

namespace ExactValuationCover

open scoped BigOperators

/-- If every choice leaves out one of p cells, summing all p inequalities
bounds the total weight of their row. -/
theorem row_bound (p : ℕ) (w : Fin p → ℚ) (B : ℚ)
    (h : ∀ j, (∑ i, w i) - w j ≤ B) :
    ((p : ℚ) - 1) * (∑ i, w i) ≤ (p : ℚ) * B := by
  have hs := Finset.sum_le_sum
    (s := (Finset.univ : Finset (Fin p))) (fun j _ => h j)
  simp only [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul] at hs
  nlinarith only [hs]

/-- Abstract quadratic-image game: one exceptional cell, m ordinary rows,
each with 2m+1 lifts. If every local choice covers weight at most B,
the entire weight is at most (2m+3) B / 2. -/
theorem weight_bound (m : ℕ) (hm : 0 < m)
    (c B : ℚ) (w : Fin m → Fin (2 * m + 1) → ℚ)
    (hc : c ≤ B)
    (hw : ∀ i j, (∑ t, w i t) - w i j ≤ B) :
    2 * (c + ∑ i, ∑ j, w i j) ≤ (2 * (m : ℚ) + 3) * B := by
  let T : Fin m → ℚ := fun i => ∑ j, w i j
  have hr : ∀ i, (2 * (m : ℚ)) * T i ≤ (2 * (m : ℚ) + 1) * B := by
    intro i
    have h := row_bound (2 * m + 1) (w i) B (hw i)
    push_cast at h
    dsimp [T]
    nlinarith only [h]
  have hs := Finset.sum_le_sum
    (s := (Finset.univ : Finset (Fin m))) (fun i _ => hr i)
  rw [← Finset.mul_sum] at hs
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul] at hs
  have hmQ : 0 < (m : ℚ) := by exact_mod_cast hm
  have ht : 2 * (∑ i, T i) ≤ (2 * (m : ℚ) + 1) * B := by
    by_contra! hbad
    have hmul := mul_lt_mul_of_pos_left hbad hmQ
    nlinarith only [hs, hmul]
  dsimp [T] at ht
  nlinarith only [ht, hc]

/-- The constant is attained in the abstract model: the critical weight is
2m and every ordinary cell has weight one. Every row choice covers 2m. -/
theorem sharp_weights (m : ℕ) :
    let c : ℚ := 2 * (m : ℚ)
    let B : ℚ := c
    let w : Fin m → Fin (2 * m + 1) → ℚ := fun _ _ => 1
    c = B ∧
      (∀ i j, (∑ t, w i t) - w i j = B) ∧
      2 * (c + ∑ i, ∑ j, w i j) = (2 * (m : ℚ) + 3) * B := by
  dsimp
  constructor
  · rfl
  constructor
  · intro i j
    simp [Finset.sum_const, nsmul_eq_mul]
    ring
  · simp [Finset.sum_const, nsmul_eq_mul]
    ring

#print axioms row_bound
#print axioms weight_bound
#print axioms sharp_weights

end ExactValuationCover
