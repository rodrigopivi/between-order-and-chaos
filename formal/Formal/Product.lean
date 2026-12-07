import Mathlib
import Formal.Peak

/-!
# The product rule `X = K(ρ) · F`

`X` is the intensity of experience, `K ∈ [0, 1]` is integrated coherence and
`F ≥ 0` is the rate of differentiation (bits per second). In the model, `X`
has the units of `F`.

This file proves the properties of the multiplicative form:

1. `X = 0` exactly when `K = 0` or `F = 0`: neither factor can compensate for
   the absence of the other (an additive model would not have this property);
2. `X` grows with each factor when the other is positive;
3. with the energy ceiling `F ≤ c · E` taken as an assumption, `X ≤ c · E`;
4. for a fixed positive `F`, `X` as a function of `ρ` inherits the interior
   peak of `K`.

The energy ceiling is a biophysical assumption (metabolic energy limits how much
neural activity can be sustained), stated as a hypothesis rather than proved.
-/

namespace Differentiation

/-- Intensity of experience in the model. -/
def X (K F : ℝ) : ℝ := K * F

/-- Experience vanishes exactly when coherence or differentiation vanishes. -/
theorem X_eq_zero_iff (K F : ℝ) : X K F = 0 ↔ K = 0 ∨ F = 0 :=
  mul_eq_zero

/-- An additive model does not have this property: with `K = 0`, `K + F` can
still be positive. -/
theorem additive_differs : ∃ K F : ℝ, X K F = 0 ∧ 0 < K + F :=
  ⟨0, 1, by simp [X], by norm_num⟩

theorem X_nonneg {K F : ℝ} (hK : 0 ≤ K) (hF : 0 ≤ F) : 0 ≤ X K F :=
  mul_nonneg hK hF

theorem X_mono_F {K F₁ F₂ : ℝ} (hK : 0 ≤ K) (h : F₁ ≤ F₂) : X K F₁ ≤ X K F₂ :=
  mul_le_mul_of_nonneg_left h hK

theorem X_strictMono_F {K F₁ F₂ : ℝ} (hK : 0 < K) (h : F₁ < F₂) :
    X K F₁ < X K F₂ :=
  mul_lt_mul_of_pos_left h hK

theorem X_mono_K {K₁ K₂ F : ℝ} (hF : 0 ≤ F) (h : K₁ ≤ K₂) : X K₁ F ≤ X K₂ F :=
  mul_le_mul_of_nonneg_right h hF

theorem X_strictMono_K {K₁ K₂ F : ℝ} (hF : 0 < F) (h : K₁ < K₂) :
    X K₁ F < X K₂ F :=
  mul_lt_mul_of_pos_right h hF

/-- With coherence at most 1 and the energy ceiling `F ≤ c · E`, experience is
bounded by the energy available. -/
theorem X_le_energy {K F c E : ℝ} (hK1 : K ≤ 1) (hF : 0 ≤ F)
    (hFE : F ≤ c * E) : X K F ≤ c * E := by
  unfold X
  calc K * F ≤ 1 * F := mul_le_mul_of_nonneg_right hK1 hF
    _ = F := one_mul F
    _ ≤ c * E := hFE

/-- For a fixed positive rate of differentiation, experience as a function of
`ρ` peaks strictly between order and disorder. -/
theorem X_interior_peak (K : ℝ → ℝ) (F : ℝ) (hF : 0 < F)
    (hK : ContinuousOn K (Set.Icc 0 1)) (h0 : K 0 = 0) (h1 : K 1 = 0)
    (hpos : ∃ r ∈ Set.Icc (0 : ℝ) 1, 0 < K r) :
    ∃ r ∈ Set.Ioo (0 : ℝ) 1, ∀ s ∈ Set.Icc (0 : ℝ) 1, X (K s) F ≤ X (K r) F := by
  have hc : ContinuousOn (fun r => K r * F) (Set.Icc 0 1) :=
    hK.mul continuousOn_const
  obtain ⟨q, hq, hKq⟩ := hpos
  have := interior_peak (fun r => K r * F) hc (by simp [h0]) (by simp [h1])
    ⟨q, hq, mul_pos hKq hF⟩
  simpa [X] using this

end Differentiation
