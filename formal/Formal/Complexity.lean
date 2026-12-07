import Mathlib

/-!
# Statistical complexity vanishes at both extremes

The framework measures coherence as statistical complexity `C = H · D`:

* `H` is the normalized Shannon entropy of a distribution
  (0 for total order, 1 for total disorder);
* `D` is the disequilibrium, the squared distance to the uniform distribution.

This file proves the properties the framework relies on:

1. `C ≥ 0` for every distribution;
2. `C = 0` for a fully ordered distribution (all probability on one state);
3. `C = 0` for the uniform distribution (total disorder);
4. `D = 0` exactly when the distribution is uniform;
5. there are distributions in between with `C > 0`.

Together, 2, 3 and 5 are the formal core of the inverted U:
complexity is zero at both extremes and positive between them.
-/

open Real Finset

namespace Differentiation

/-- A probability distribution on `n` states. -/
structure Dist (n : ℕ) where
  p : Fin n → ℝ
  nonneg : ∀ i, 0 ≤ p i
  sum_one : ∑ i, p i = 1

variable {n : ℕ}

/-- Shannon entropy, in nats: `-Σ pᵢ log pᵢ`. -/
noncomputable def entropy (P : Dist n) : ℝ := ∑ i, negMulLog (P.p i)

/-- Normalized entropy `H = S / log n`. -/
noncomputable def H (P : Dist n) : ℝ := entropy P / Real.log n

/-- Disequilibrium: squared distance to the uniform distribution. -/
noncomputable def D (P : Dist n) : ℝ := ∑ i, (P.p i - 1 / (n : ℝ)) ^ 2

/-- Statistical complexity `C = H · D`. -/
noncomputable def C (P : Dist n) : ℝ := H P * D P

lemma p_le_one (P : Dist n) (i : Fin n) : P.p i ≤ 1 := by
  have h := Finset.single_le_sum (fun j _ => P.nonneg j) (Finset.mem_univ i)
  rw [P.sum_one] at h
  exact h

lemma log_n_nonneg (n : ℕ) : 0 ≤ Real.log n := by
  rcases Nat.eq_zero_or_pos n with h | h
  · simp [h]
  · exact Real.log_nonneg (by exact_mod_cast Nat.one_le_of_lt h)

theorem entropy_nonneg (P : Dist n) : 0 ≤ entropy P :=
  Finset.sum_nonneg fun i _ => negMulLog_nonneg (P.nonneg i) (p_le_one P i)

theorem H_nonneg (P : Dist n) : 0 ≤ H P :=
  div_nonneg (entropy_nonneg P) (log_n_nonneg n)

theorem D_nonneg (P : Dist n) : 0 ≤ D P :=
  Finset.sum_nonneg fun _ _ => sq_nonneg _

/-- Complexity is never negative. -/
theorem C_nonneg (P : Dist n) : 0 ≤ C P :=
  mul_nonneg (H_nonneg P) (D_nonneg P)

/-- Complexity is zero exactly when entropy or disequilibrium is zero. -/
theorem C_eq_zero_iff (P : Dist n) : C P = 0 ↔ H P = 0 ∨ D P = 0 :=
  mul_eq_zero

/-- Disequilibrium is zero exactly for the uniform distribution. -/
theorem D_eq_zero_iff (P : Dist n) : D P = 0 ↔ ∀ i, P.p i = 1 / (n : ℝ) := by
  unfold D
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg _)]
  constructor
  · intro h i
    have h2 := h i (Finset.mem_univ i)
    exact sub_eq_zero.mp ((pow_eq_zero_iff two_ne_zero).mp h2)
  · intro h i _
    rw [h i]
    simp

/-! ## Total order: all probability on one state -/

/-- The fully ordered distribution concentrated on state `k`. -/
noncomputable def delta (k : Fin n) : Dist n where
  p i := if i = k then 1 else 0
  nonneg i := by by_cases h : i = k <;> simp [h]
  sum_one := by simp

theorem entropy_delta (k : Fin n) : entropy (delta k) = 0 := by
  unfold entropy
  apply Finset.sum_eq_zero
  intro i _
  by_cases h : i = k <;> simp [delta, h, negMulLog_zero, negMulLog_one]

/-- Complexity is zero at total order. -/
theorem C_delta (k : Fin n) : C (delta k) = 0 := by
  unfold C H
  rw [entropy_delta, zero_div, zero_mul]

/-! ## Total disorder: the uniform distribution -/

/-- The uniform distribution on `n ≥ 1` states. -/
noncomputable def uniform (n : ℕ) (hn : 0 < n) : Dist n where
  p _ := 1 / (n : ℝ)
  nonneg _ := by positivity
  sum_one := by
    have : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
    simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin]
    field_simp

/-- Complexity is zero at total disorder. -/
theorem C_uniform (n : ℕ) (hn : 0 < n) : C (uniform n hn) = 0 := by
  unfold C
  have hD : D (uniform n hn) = 0 := (D_eq_zero_iff _).mpr fun _ => rfl
  rw [hD, mul_zero]

/-! ## In between: complexity is positive -/

lemma negMulLog_pos' {x : ℝ} (h0 : 0 < x) (h1 : x < 1) : 0 < negMulLog x := by
  have hl : Real.log x < 0 := Real.log_neg h0 h1
  unfold negMulLog
  nlinarith [mul_pos h0 (neg_pos.mpr hl)]

/-- A two-state distribution between order and disorder: (3/4, 1/4). -/
noncomputable def between : Dist 2 where
  p := ![3 / 4, 1 / 4]
  nonneg i := by fin_cases i <;> simp <;> norm_num
  sum_one := by simp [Fin.sum_univ_two]; norm_num

theorem entropy_between_pos : 0 < entropy between := by
  unfold entropy between
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons]
  have h1 : 0 < negMulLog (3 / 4 : ℝ) := negMulLog_pos' (by norm_num) (by norm_num)
  have h2 : 0 < negMulLog (1 / 4 : ℝ) := negMulLog_pos' (by norm_num) (by norm_num)
  linarith

theorem D_between_pos : 0 < D between := by
  unfold D between
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons]
  norm_num

/-- Between the extremes, complexity is strictly positive. -/
theorem C_between_pos : 0 < C between := by
  unfold C H
  have hlog : 0 < Real.log ((2 : ℕ) : ℝ) := by
    rw [Nat.cast_ofNat]
    exact Real.log_pos (by norm_num)
  exact mul_pos (div_pos entropy_between_pos hlog) D_between_pos

/-- The inverted U, in its discrete form: complexity is zero at total order and at
total disorder, and positive somewhere in between. -/
theorem complexity_zero_at_both_extremes :
    (∀ (n : ℕ) (k : Fin n), C (delta k) = 0) ∧
    (∀ (n : ℕ) (hn : 0 < n), C (uniform n hn) = 0) ∧
    (∃ P : Dist 2, 0 < C P) :=
  ⟨fun _ k => C_delta k, C_uniform, ⟨between, C_between_pos⟩⟩

end Differentiation
