# Formal proofs (Lean 4)

[Español](#español)

This folder checks, by computer, the mathematical core of the framework. The proofs are simple (one is the extreme value theorem, another that a product is zero when a factor is zero): they show the formula is internally consistent, not that it is true, and they are not evidence for the model. It uses [Lean 4](https://lean-lang.org) and its mathematics library, Mathlib. Every push runs the proofs on GitHub Actions; the badge in the main README shows whether they pass.

## What is proved

| File | Theorem | In plain words |
| --- | --- | --- |
| `Complexity.lean` | `complexity_zero_at_both_extremes` | Statistical complexity C = H · D is zero when all probability sits on one state (total order), zero for the uniform distribution (total disorder), and positive for some distribution in between. |
| `Complexity.lean` | `C_nonneg`, `D_eq_zero_iff` | C is never negative, and the distance to uniform, D, is zero exactly for the uniform distribution. |
| `Peak.lean` | `interior_peak` | Any continuous K(ρ) on [0, 1] that is zero at both ends and positive somewhere reaches its maximum strictly between 0 and 1. |
| `Product.lean` | `X_eq_zero_iff` | X = K · F is zero exactly when K or F is zero: neither factor can make up for the absence of the other. |
| `Product.lean` | `additive_differs` | An additive model K + F does not have that property. |
| `Product.lean` | `X_mono_F`, `X_mono_K` | X grows with each factor when the other is positive. |
| `Product.lean` | `X_le_energy` | If K ≤ 1 and the energy ceiling F ≤ c · E holds, then X ≤ c · E. |
| `Product.lean` | `X_interior_peak` | For a fixed positive F, X as a function of ρ peaks strictly between order and disorder. |
| `Axioms.lean` | `#print axioms` | Lists the logical axioms each result depends on: only Lean's standard ones, with no `sorry`. |

## What is not proved

- That experience *is* differentiation. It is a postulate of the framework.
- That real brains follow the model. That is what the data analyses test.
- The energy ceiling itself. It is a biophysical assumption (metabolic energy limits sustained neural activity), stated as a hypothesis.

Note: C here uses the classic López-Ruiz, Mancini and Calbet disequilibrium (squared distance to uniform), as the framework document defines it. The Python code's `complejidad_estadistica` used a Jensen-Shannon version (Rosso); that measure was rejected in the synthetic benchmark.

## Run it yourself

```bash
cd formal
lake exe cache get   # downloads the precompiled Mathlib
lake build
```

Requires [elan](https://github.com/leanprover/elan). The Lean and Mathlib versions are pinned in `lean-toolchain` and `lake-manifest.json`.

---

## Español

Esta carpeta comprueba por computadora el núcleo matemático del marco, con Lean 4 y su biblioteca Mathlib. Las pruebas son sencillas: muestran que la fórmula es coherente por dentro, no que sea verdadera, y no son evidencia a favor del modelo. Cada push corre las pruebas en GitHub Actions.

- **Complejidad nula en ambos extremos:** C = H · D vale cero en el orden total y en el desorden total, y es positiva en algún punto intermedio.
- **Pico interior:** toda K(ρ) continua en [0, 1], nula en los extremos y positiva en algún punto, alcanza su máximo estrictamente entre 0 y 1.
- **Regla del producto:** X = K · F es cero exactamente cuando K o F es cero; crece con cada factor; con el techo energético F ≤ c · E, X ≤ c · E; y con F fija, X tiene su pico entre el orden y el desorden.

No se prueba que la experiencia sea diferenciación (es un postulado), ni que los cerebros reales sigan el modelo (eso lo prueban los datos), ni el techo energético (es un supuesto biofísico).
