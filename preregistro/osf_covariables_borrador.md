# Draft registration: F and ρ against known confounds in N2 sleep

**Status: published in this repository before the covariates were computed; not filed in an independent registry, so the analysis is labeled exploratory.** Results: `results/covariables_modelos.csv` and the section "F and ρ against known confounds" of `docs/marco_en.md`. Neither F nor ρ predicted reports with the covariates in the model.

## 1. Question

Do the rate of differentiation (F) and the order–disorder index (ρ) still predict whether people report an experience on awakening from N2 sleep, once three known confounds are in the model: slow-wave (delta) power, the aperiodic (1/f) exponent of the spectrum, and muscle activity?

## 2. What is already known and what is not (data access statement)

- Dataset: DREAM database, "Tononi Serial Awakenings" (Siclari and colleagues), CC-BY-4.0. 287 awakenings from 39 subjects in N2 sleep, 256-channel EEG.
- **These data have already been analyzed by us for F, ρ and I** (results in `results/suenos_resultados.csv`). F and ρ were higher before awakenings with experience; the robustness checks after an external review are in `results/robustez_suenos.csv`.
- **Delta power, the aperiodic exponent and the muscle index have not been computed** on these data by us, and their association with reports has not been looked at. The original authors reported that reports of experience go with less low-frequency power over posterior regions.

## 3. Hypotheses

- **H1.** With delta power, aperiodic exponent and muscle index in the model, F still predicts experience (yes vs no): its coefficient is positive.
- **H2.** Same for ρ.

Both are one-sided. If neither holds, the conclusion is that, in these data, F and ρ add nothing detectable beyond known spectral and muscle effects.

## 4. Variables

All computed on the same window as the earlier analysis: from 22 to 2 s before the end of each recording (20 s), scalp channels only (coordinate z > 0), same artifact rules (a channel is dropped if its peak-to-peak amplitude exceeds 500 µV; the awakening is dropped if more than 25% of channels are dropped).

- **Outcome:** experience (1) vs no experience (0). Awakenings with "experience without recall" are excluded from the primary analysis.
- **F and ρ:** exactly as in the frozen code (`medidas_kf.py`, `analizar_suenos.py`; SHA-256 in `congelado.sha256`): 250 Hz, 0.5–45 Hz filter, average reference.
- **Delta power (covariate):** Welch spectrum per channel (4 s Hann windows, 50% overlap) on the 0.5–45 Hz, 250 Hz data; log10 of the ratio of power at 1–4 Hz to power at 1–45 Hz; averaged across scalp channels.
- **Aperiodic exponent (covariate):** `specparam` (formerly FOOOF), fixed aperiodic mode, 2–40 Hz, peak width limits 1–8 Hz, at most 6 peaks, fitted to the spectrum averaged across scalp channels. Awakenings with fit R² < 0.90 are excluded and counted.
- **Muscle index (covariate):** from the original 500 Hz data, 0.5–120 Hz filter, average reference; log10 of mean power at 70–110 Hz over the outermost scalp channels (the quarter of scalp channels with the lowest z coordinate).

## 5. Analysis

- Two models, one for F and one for ρ (they correlate at about 0.76 within subjects, so they are not put in the same model).
- Logistic regression fitted by GEE, clustered by subject, exchangeable working correlation.
- Every predictor centered within subject and standardized across the sample.
- Test: one-sided Wald test that the coefficient of F (model 1) or ρ (model 2) is greater than zero. Holm correction across the two tests, family-wise alpha 0.05.
- Sample: every awakening that passes the exclusions; no sample-size decision is left open. Counts of exclusions are reported.

**Secondary (exploratory, labeled as such):** the same models with rated intensity (perception + thought, 0–10) as outcome among awakenings with experience, using a linear GEE; and each covariate's own association with reports.

## 6. Inverted U: where wakefulness is expected to sit

The inverted U cannot fail until it is said which side of the peak wakefulness is on. This plan does not settle that by decision. It states the expectation that published evidence supports, with its uncertainty, so that later data can confirm or correct it:

- **Expectation:** wakefulness sits somewhat on the ordered side of the peak. Moving from wake toward more disorder (higher ρ) should at first increase the intensity of experience; total disorder should end it.
- **Basis in the literature:** the entropic brain hypothesis proposes that entropy is suppressed in normal waking consciousness, so the waking brain operates just below criticality, and that psychedelics move it closer (Carhart-Harris et al., 2014, *Frontiers in Human Neuroscience* 8:20). Toker et al. (2022, *PNAS* 119(7):e2024455119) found that slow cortical dynamics in conscious states operate near the edge-of-chaos critical point, move away from it under anesthesia, generalized seizures and coma, and move closer to it after LSD.
- **Uncertainty:** neither study uses our ρ, so the correspondence between their measures and ours is itself an assumption. No location of the peak on the ρ scale is fixed.
- **What would correct it:** a state with ρ clearly above wakefulness in which reported intensity is lower than in wakefulness, with no change in K. If that is observed, the expectation is revised and the revision is documented.

This part is not tested by the N2 data.

## 7. Deviations

- The spectral fit used `fooof` 1.1.0, the stable release of the same algorithm, because `specparam` had only pre-release versions available.


Any change to variables, parameters or exclusions after registration will be reported as a deviation, with its reason, and the affected results will be labeled exploratory.
