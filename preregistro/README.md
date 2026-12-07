# Preregistration / Prerregistro

**Honest scope note.** The predictions below were written and timestamped in a shared document with version history *before* the data were downloaded or analyzed. They were **not** filed in an independent registry such as OSF. Treat them as transparent, time-stamped predictions, not as a formal preregistration.

**Nota de alcance.** Las predicciones se escribieron con fecha y hora en un documento con historial de versiones, *antes* de descargar o analizar los datos. **No** se registraron en un registro independiente como OSF. Son predicciones transparentes y fechadas, no un prerregistro formal.

All times are UTC−5, 6 December 2026.

## 1. HMC confirmation in new subjects (18:35)

Frozen code, verified before running (`congelado.sha256`):

```
3b31112e6a60d39b7fbc65127650c6a8dfee0a75a997daf1657a39d35c4f4fe2  medidas_kf.py
ef0ac09223b9731e31bdd94f866189752908f0b61c3c2a53519bd08601c86344  analizar_hmc.py
```

Sample: SN013–SN040 (SN014 does not exist; 2 subjects without N3 excluded by rule → 25).

| Prediction | Criterion | Result |
| --- | --- | --- |
| P1: ρ is lowest in N3 | ≥ 80% of subjects and binomial p < 0.05 | 24/25 (96%), p = 7.7×10⁻⁷ ✔ |
| P2: ρ(REM) > ρ(N3) | same | 24/25 (96%), p = 7.7×10⁻⁷ ✔ |
| P3: F(wake) > F(N3) | same | 25/25 (100%), p = 3.0×10⁻⁸ ✔ |

## 2. Ketamine TMS-EEG (19:55)

Not blind: the original authors had already reported that PCI does not change and spontaneous diversity rises. The new part is testing our own measures.

| Prediction | Result |
| --- | --- |
| Perturbational K unchanged | 4/10 up, p = 0.92 ✔ |
| F higher on ketamine | 8/10, p = 0.037 ✔ |
| ρ higher on ketamine | 10/10, p = 0.002 ✔ |

## 3. Reported experience in N2 sleep, DREAM (20:02; parameters fixed 20:14)

| Prediction | Result |
| --- | --- |
| P1: F higher before awakenings with experience | 28/39 subjects, p = 0.007 ✔ |
| P2: ρ higher before awakenings with experience | 25/39 subjects, p = 0.016 ✔ |
| P3: F correlates with rated intensity | r = 0.22, n = 124, p = 0.008 ✔ (pooled across awakenings; not significant when tested across subjects, p = 0.097, see `results/robustez_suenos.csv`) |
| P4: effect larger over posterior channels | 19/39, p = 0.34 ✘ |

## 4. F and ρ against known confounds (exploratory)

Plan in [`osf_covariables_borrador.md`](osf_covariables_borrador.md), published here before the covariates were computed but not in an independent registry. Result: with delta power, the 1/f exponent and a muscle index in the model, neither F (one-sided p = 0.65) nor ρ (p = 0.28) predicted reports. It also states, from published evidence and with its uncertainty, which side of the inverted U's peak wakefulness is expected to be on.

## 5. Differentiation beyond the spectrum (exploratory)

Plan in [`plan_sustitutos.md`](plan_sustitutos.md), published before computing. With phase-randomized surrogates that keep the power spectrum, almost all of the changes in F and ρ are reproduced. Only S4 (ρ on ketamine) passed correction, with a negligible effect; S1 (F before dream reports) pointed the predicted way but did not survive correction, and a replication planned before downloading two new datasets (33 people) failed: neither F beyond the spectrum (p = 0.32) nor raw F (p = 0.65) was higher before reports of experience.

The full wording of each prediction, the analysis rules and the corrections made along the way are in [`../docs/marco_en.md`](../docs/marco_en.md) (English) and [`../docs/marco_es.md`](../docs/marco_es.md) (Español).
