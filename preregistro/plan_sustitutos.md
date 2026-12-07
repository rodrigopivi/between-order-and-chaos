# Plan: differentiation beyond the spectrum (phase-randomized surrogates)

**Status:** published in this repository before any of the measures below were computed. Not filed in an independent registry, so the results are labeled exploratory. **Result:** only S4 passed the Holm correction, with an effect under 1% of the raw change; S1 went in the predicted direction (24 of 39, p = 0.036) but did not survive correction (0.109). See `results/sustitutos_pruebas.csv` and the section "Differentiation beyond the spectrum" in `docs/marco_en.md`.

## Why

With slow-wave power, the 1/f exponent and high-frequency power in the model, F and ρ no longer separated reports of experience in N2 sleep, nor ketamine from wake. Those covariates may also absorb part of a real effect. A cleaner test asks how much differentiation a signal has *beyond what its power spectrum alone would produce*.

## Measure

For each 20 s window (DREAM) or 8 s epoch (ketamine):

1. Make 5 multivariate phase-randomized surrogates: the Fourier phases of all channels are replaced by the same random phases, which keeps every channel's power spectrum and the cross-spectra between channels, and destroys the remaining temporal structure. Seeds 0–4.
2. Compute F and ρ with the frozen code on the real signal and on each surrogate.
3. **F_beyond = F(real) − mean F(surrogates)**, and likewise **ρ_beyond**.

To keep the computation tractable on the 256-channel DREAM data, F, ρ and the surrogates use the same fixed set of 32 scalp channels already used for I in the earlier analysis (chosen at random with seed 0). Preprocessing, windows and exclusions are otherwise unchanged.

## Predictions (one-sided)

- **S1.** F_beyond is higher before awakenings with experience than without (within-subject means, Wilcoxon, 39 subjects).
- **S2.** ρ_beyond, same comparison.
- **S3.** F_beyond is higher on ketamine than in wake (subject means over both eye conditions, Wilcoxon, 10 subjects).
- **S4.** ρ_beyond, same comparison.

Holm correction across the four tests, family-wise alpha 0.05.

## What would count against the framework's measures

If none holds, the conclusion is that, in these data, F and ρ show no differentiation beyond what the power spectrum produces, and the README will say so. If some hold, they are exploratory findings to be tested in new data.

## Replication in new data (added before downloading these datasets)

The only hint left was S1: F beyond the spectrum higher before reported experience in N2 (24 of 39, p = 0.036 uncorrected). It is tested once, in data never analyzed here, with everything fixed now:

- **Data:** two open datasets of the DREAM database with several N2 awakenings per person: *Zhang & Wamsley 2019* (doi:10.6084/m9.figshare.22226692) and *DeGennaro Multiple awakenings* (doi:10.6084/m9.figshare.22086266).
- **Awakenings:** last sleep stage N2, labeled "Experience" or "No experience" (others excluded). Subjects with at least one of each type.
- **Signal:** EEG channels only (no EOG, EMG or ECG); if more than 32, a fixed random set of 32 (seed 0, taken from the sorted channel names); resampled to 250 Hz, 0.5–45 Hz, average reference; window from 22 to 2 s before the end of the recording; same artifact rules as before.
- **Measure:** F\_beyond with 5 multivariate phase-randomized surrogates (seeds 0–4), exactly as in `src/sustitutos.py`.
- **Single primary test (R1):** subject-mean F\_beyond with experience minus without, pooled over both datasets, one-sided Wilcoxon, alpha 0.05.
- **Secondary, reported but not used to decide:** each dataset separately, ρ\_beyond, and raw F.
- **Decision:** if R1 fails, the N2 hint is treated as not replicated.

**Result:** R1 failed (18 of 33 subjects, one-sided p = 0.32). The N2 hint is not replicated, and raw F and ρ were not higher before reports of experience in these new data either. See `results/replica_sustitutos_pruebas.csv`.
