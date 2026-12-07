import Formal.Complexity
import Formal.Peak
import Formal.Product

/-!
# Axiom check

Lists the logical axioms each main theorem depends on. They should be only
Lean's standard ones (`propext`, `Classical.choice`, `Quot.sound`): no `sorry`
and no extra assumptions hidden in the proofs.
-/

#print axioms Differentiation.complexity_zero_at_both_extremes
#print axioms Differentiation.D_eq_zero_iff
#print axioms Differentiation.interior_peak
#print axioms Differentiation.X_eq_zero_iff
#print axioms Differentiation.X_le_energy
#print axioms Differentiation.X_interior_peak
