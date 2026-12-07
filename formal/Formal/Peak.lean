import Mathlib

/-!
# The inverted U has a peak strictly inside

`K(ρ)` is integrated coherence as a function of `ρ`, the position between total
order (`ρ = 0`) and total disorder (`ρ = 1`). The framework assumes that `K` is
continuous, zero at both ends and positive somewhere. Under those assumptions
alone, `K` reaches its maximum at an interior point: the most coherent state is
neither fully ordered nor fully disordered.
-/

namespace Differentiation

/-- A continuous coherence profile that vanishes at both ends and is positive
somewhere peaks strictly between order and disorder. -/
theorem interior_peak (K : ℝ → ℝ) (hK : ContinuousOn K (Set.Icc 0 1))
    (h0 : K 0 = 0) (h1 : K 1 = 0) (hpos : ∃ r ∈ Set.Icc (0 : ℝ) 1, 0 < K r) :
    ∃ r ∈ Set.Ioo (0 : ℝ) 1, ∀ s ∈ Set.Icc (0 : ℝ) 1, K s ≤ K r := by
  obtain ⟨r, hr, hmax⟩ :=
    isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.mpr zero_le_one) hK
  have hmax' : ∀ s ∈ Set.Icc (0 : ℝ) 1, K s ≤ K r := isMaxOn_iff.mp hmax
  obtain ⟨q, hq, hKq⟩ := hpos
  have hKr : 0 < K r := lt_of_lt_of_le hKq (hmax' q hq)
  refine ⟨r, ⟨?_, ?_⟩, hmax'⟩
  · rcases eq_or_lt_of_le hr.1 with h | h
    · rw [← h, h0] at hKr
      exact absurd hKr (lt_irrefl 0)
    · exact h
  · rcases eq_or_lt_of_le hr.2 with h | h
    · rw [h, h1] at hKr
      exact absurd hKr (lt_irrefl 0)
    · exact h

end Differentiation
