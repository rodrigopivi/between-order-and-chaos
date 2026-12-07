# Differentiation framework: a testable model of experience

[Español](README.es.md)

[![Lean proofs](https://github.com/rodrigopivi/between-order-and-chaos/actions/workflows/lean.yml/badge.svg)](https://github.com/rodrigopivi/between-order-and-chaos/actions/workflows/lean.yml)

**Experience may depend on how a brain differentiates: not too ordered, not too random, and actually flowing.** This repository holds a philosophical framework turned into measurable predictions, the code that tests them on open EEG data, and every result, including the ones that failed.

> Status, 7 December 2026: what has been observed so far matches known findings on brain-signal complexity, and once known spectral changes are controlled, F and ρ no longer separate the states tested. None of the framework's own predictions has been tested yet.

## Where it comes from

This did not start with the brain. It started as a general picture in which information, space, time and experience are aspects of one principle, **differentiation**: information is difference, space is the field of relations between what is differentiated, time is the local flow of differentiation, and experience is differentiation seen from the inside. Ideas from physics, information theory, complexity science, neuroscience, philosophy of mind and a contemplative tradition converge on it. After four rounds of objections, part of that picture took a measurable form, and the brain is the first place where it can be tested. The broader claims about space, time and reality remain philosophical: the data here do not test them.

## The idea in one formula

```
X = K(ρ) × F
```

| Symbol | What it means | How it is measured |
| --- | --- | --- |
| **X** | Intensity of experience: how much differentiation is lived at a given moment, that is, how many distinctions what is experienced holds. It does not refer to its emotional charge | Only indirectly, as an ordinal measure: whether people report an experience on awakening (yes / without recall / no) and how they rate perception and thought (0–10) |
| **F** | Rate of differentiation: how many new states the brain produces per second | Lempel-Ziv rate of the EEG, in bits/s |
| **ρ** | Position between total order (0) and total disorder (1) | Weighted permutation entropy × (1 − global synchrony) |
| **K** | Integrated coherence: a response that is both widespread and varied | Response to a TMS pulse: integration × differentiation |

**How X is quantified.** In theory, X has the units of F: K is unitless between 0 and 1, so X = K · F is coherent differentiation in bits per second. Dividing by the energy ceiling, X / F_max, would place it between 0 and 1. In practice, experience cannot be read off the brain on that scale. What we can measure is ordinal: whether there was an experience and how intense people rate it. So the tests never compare raw numbers between X and K · F. They ask whether the order holds: within the same person, are F, ρ and K higher when experience is present or more intense? That is why the analyses use within-subject rank tests and correlations. Testing the exact multiplicative form will need conjoint measurement, which checks whether an ordinal X is a monotonic function of K · F.

The model predicts that experience fades at **both** extremes: when the brain is too ordered (deep sleep, or pathological hypersynchrony) and when it is too random, and peaks in between.

**About the notation K(ρ).** K is measured on its own, from the brain's response to a TMS pulse; it is not computed from ρ. Writing K(ρ) states the framework's assumption that coherence depends on the position between order and disorder, and that dependence has not been tested yet.

## Formal proofs

The mathematical core of the model is checked by computer in [Lean 4](https://lean-lang.org), in [`formal/`](formal/). Proved: complexity C = H · D is zero at total order and at total disorder and positive in between; any continuous K(ρ) that vanishes at both ends peaks strictly inside; and X = K · F is zero exactly when either factor is zero, grows with each, and stays below an energy ceiling taken as an assumption. The postulate that experience is differentiation, and the claim that brains follow the model, are not things Lean can prove: the first is an assumption and the second is tested with data. These proofs are simple: they show the formula is internally consistent, not that it is true.

## Where the evidence stands

**In short:** what has been confirmed so far is consistent with what was already known: brain-signal complexity is higher when there is more experience. None of the predictions that are specific to this framework has been tested yet: the K × F product, the inverted U, and K being necessary. And once slow-wave power, the 1/f exponent and muscle activity are in the model, neither F nor ρ predicts dream reports any more. An external review (summarized below) made this point, and the labels here follow it.

- **F, the rate of differentiation: consistent with prior literature.** It drops from wake to deep sleep in every subject tested (42 of 42) and rises on ketamine (8 of 10), as earlier Lempel-Ziv studies found. Before dream reports it is higher in 28 of 39 subjects, but this is fragile: with only subjects who have at least two awakenings of each type, it drops to 18 of 27 (p = 0.058), and its link with rated intensity is not significant once tested across subjects (mean r = 0.22, p ≈ 0.10). With slow-wave (delta) power, the 1/f exponent and a muscle index in the model, it no longer predicts reports at all (one-sided p = 0.65): within subjects, F correlates −0.83 with delta power and −0.73 with the exponent, so in these data it cannot be told apart from those known spectral effects. On ketamine, the rise in F and ρ also disappears once spectral changes are in the model: high-frequency power rises in 10 of 10 people and the 1/f exponent flattens in 9 of 10, and with them as covariates the ketamine effect on F and ρ reverses sign. Whether that spectral shift is muscle or neural activity cannot be told from these recordings. A second check with phase-randomized surrogates, which keep the power spectrum exactly, confirms it: they reproduce almost all of the changes in F and ρ ([`src/sustitutos.py`](src/sustitutos.py), [`results/sustitutos_pruebas.csv`](results/sustitutos_pruebas.csv)). The only hint of differentiation beyond the spectrum was in N2 sleep (24 of 39 subjects, p = 0.036, not significant after correction). A replication planned before downloading two new DREAM datasets (33 people) failed: neither F beyond the spectrum (p = 0.32) nor raw F (p = 0.65) was higher before reports of experience ([`src/replica_sustitutos.py`](src/replica_sustitutos.py), [`results/replica_sustitutos_pruebas.csv`](results/replica_sustitutos_pruebas.csv)).
- **ρ, the position between order and disorder: consistent with prior literature.** A prediction written before seeing the data held in 24 of 25 new subjects (lowest in deep sleep, REM above it), but almost any entropy measure gives that ordering. It rises on ketamine (10 of 10) and is higher before dream reports (25 of 39; 19 of 27 in the stricter subset, p = 0.016). ρ and F are strongly correlated, and it has not been shown that ρ measures anything F does not. With the same covariates, ρ no longer predicts reports either (one-sided p = 0.28; 0.57 after Holm correction).
- **K, integrated coherence: a replication.** On simulated networks it behaves as required. On ketamine it stays stable, which replicates what the dataset's authors already reported with PCI; our K is essentially PCI computed on scalp channels.
- **X = K(ρ) · F, the central claim: not tested.** It needs brain stimulation (TMS-EEG) recorded together with experience reports.
- **The inverted U: not yet falsifiable.** The framework has not said where the peak lies on ρ, so any result could fit. The next plan states which side of the peak wakefulness is expected to be on, from published evidence, so later data can confirm or correct it.
- **The broader picture** (information, space, time and the nature of reality): philosophical. The data here do not test it.

### In detail

| Component | Status | Evidence |
| --- | --- | --- |
| **F** | Consistent with prior literature | Wake > deep sleep in 5/5 (Sleep-EDF) and 37/37 subjects (HMC); rises on ketamine in 8/10 (but not once high-frequency power and the 1/f exponent are controlled); higher before dream reports in 28/39 (18/27 with ≥ 2 awakenings of each type, p = 0.058), not replicated in 33 new people (15/33); link with rated intensity not significant across subjects; does not predict reports once delta power, the 1/f exponent and muscle activity are controlled (p = 0.65) |
| **ρ** | Consistent with prior literature | Lowest in N3 with REM above it in 24/25 new subjects (predicted in advance); rises on ketamine in 10/10 (but not once the same spectral changes are controlled); higher before dream reports in 25/39 (19/27 in the stricter subset); does not predict reports once the same covariates are controlled (p = 0.28) |
| **K (perturbational)** | Replication | Passes a synthetic benchmark; stable on ketamine, as the dataset's authors reported with PCI; not yet tested here against experience, and two small published studies give opposite results |
| **X = K × F** | Not tested | Needs TMS-EEG recorded together with experience reports |
| **Inverted U** | Not yet falsifiable | The location of the peak on ρ has not been fixed in advance |
| **Competing model I × F** | Not ruled out | Its result flips with the electrode montage; in the dream data, I was *lower* before reports of experience (12/39 higher, two-sided p = 0.02, exploratory) |
| **Spectral slope as ρ** | Rejected | Places REM, the dreaming stage, at the ordered extreme |

The robustness checks are in [`src/robustez_suenos.py`](src/robustez_suenos.py) and [`results/robustez_suenos.csv`](results/robustez_suenos.csv). They were not preregistered.

### Caveats

- **Known confounds explain the dream result.** With delta power, the 1/f exponent and a muscle index in the model (GEE logistic, 231 awakenings, 39 subjects), neither F (p = 0.65) nor ρ (p = 0.28) predicts reports. F and ρ are strongly correlated with those spectral measures, so this does not show they have no effect, only that these data cannot separate it. Code: [`src/covariables_suenos.py`](src/covariables_suenos.py); results: [`results/covariables_modelos.csv`](results/covariables_modelos.csv). The same holds for ketamine ([`src/covariables_ketamina.py`](src/covariables_ketamina.py), [`results/covariables_ketamina_modelos.csv`](results/covariables_ketamina_modelos.csv)), where the published recordings are filtered near 45 Hz, so only an approximate high-frequency index (30–45 Hz) was available. The plan was published in this repository before the covariates were computed, but not filed in an independent registry, so the result is exploratory.
- F and ρ are strongly correlated (0.76 within subjects in the dream data), so they cannot yet be separated.
- Effects against reported experience are small: F is 3.6% higher before awakenings with experience.
- Predictions were time-stamped in a versioned document before analysis, not filed in a formal registry, and the repository's history does not show their chronology. Every future analysis will be registered on OSF before the data are touched. See [`preregistro/`](preregistro/).

### Mistakes found and corrected

Documented in full in [`docs/marco_en.md`](docs/marco_en.md):

1. Two spontaneous measures of K did not reach zero at the ordered extreme.
2. An unstable normalization made independent channels look most complex.
3. A conclusion about I × F from 2 channels was withdrawn after testing 4.
4. A preregistered count briefly included two subjects that the rule excluded.
5. Ketamine files were first sorted by date instead of recording number, mixing conditions.

### External review

An independent reviewer read the repository, re-ran the dream statistics and raised these points. Each was checked and is addressed here:

- **Nothing confirmed so far is specific to the framework.** Accepted: the labels above changed from "Supported" to "Consistent with prior literature".
- **The dream results are fragile.** Confirmed by re-running them (table above).
- **ρ may track the same thing as F, and the inverted U cannot yet fail.** Accepted: the next plan states, from published evidence and with its uncertainty, which side of the peak wakefulness is expected to be on.
- **Slow-wave power and muscle activity are uncontrolled confounds.** Accepted and tested: once they are controlled, neither F nor ρ predicts dream reports.
- **"First time perturbational K was computed on human data" was an overclaim.** Corrected: it is essentially PCI on scalp channels, so the ketamine result is a replication.
- **The Margolus-Levitin bound does not constrain a brain.** Accepted: the energy ceiling on F is now framed as a biophysical (metabolic) constraint.
- **The Lean proofs are correct but nearly trivial.** Accepted: they check the internal consistency of the formula, not evidence for it.
- **The ketamine script assigns conditions by file order.** This is the convention documented in the dataset's own readme; the script now cites it.
- **References were cited from memory.** The scientific references are now checked against their sources and listed with journal, volume and pages in the framework documents; two remain to be checked.

## Key results

**Reported experience in N2 sleep** (DREAM, 39 subjects, 287 awakenings; the table pools all awakenings, the figure averages per person first):

| Awakening type | F (bits/s) | ρ |
| --- | --- | --- |
| No experience (107) | 74.5 | 0.363 |
| Experience without recall (56) | 75.3 | 0.361 |
| Experience (124) | 77.2 | 0.368 |

![](figuras/experiencia_en.png)

**Ketamine vs wake** (TMS-EEG, 10 subjects): perturbational K 0.630 → 0.633 (no change, replicating the original authors' PCI result), F 109 → 114 bits/s, ρ 0.39 → 0.45 (the rises in F and ρ do not survive control for spectral changes).

![](figuras/ketamina_en.png)

**Sleep stages** (HMC, 25 new subjects, mean of subject means): ρ orders wake 0.40 > N1 0.39 > REM 0.37 > N2 0.32 > N3 0.28.

![](figuras/sueno_en.png)

Synthetic benchmark for K: low when the network is disconnected or uniform, high when it is modular.

![](figuras/banco_k_en.png)

## Repository layout

```
src/          analysis code (Python)
results/      per-epoch and per-awakening results (CSV)
preregistro/  time-stamped predictions and hashes of frozen code
figuras/      figures (PNG and SVG), made by src/figuras.py
docs/         the full framework and research log (marco_en.md, marco_es.md)
folletos/     brochures for general and technical readers (EN and ES)
formal/       Lean 4 proofs of the model's mathematical core
data/         instructions to download each dataset (raw data not included)
```

## Reproduce

```bash
pip install -r requirements.txt
python src/validar_rho.py              # synthetic check of ρ, no data needed
python src/pci_sintetico.py            # synthetic benchmark for perturbational K
python src/simulacion_potencia.py      # power simulation for the K × F interaction
HMC_CARPETA=data/hmc python src/analizar_hmc.py
python src/analizar_ketamina.py
python src/analizar_suenos.py
```

Download instructions and licenses for each dataset are in [`data/README.md`](data/README.md).

## Next steps

1. **TMS-EEG with experience reports**, to test K and the K × F interaction (about 20 subjects × 20 awakenings). No open dataset has it: in the DREAM data the recordings end before the alarm sound ([`src/buscar_perturbacion.py`](src/buscar_perturbacion.py)). Two published studies did it, with small samples and opposite results; we have asked research groups about those data.
2. **Move to perturbational measures.** F and ρ add nothing beyond the power spectrum, and their link with reported experience did not replicate. A synthetic benchmark with spectrum-matched surrogates found that no spontaneous diversity measure tested (F, spatiotemporal Lempel-Ziv, number of distinct states) captures integrated differentiation, while the perturbational K does ([`src/banco_mas_alla.py`](src/banco_mas_alla.py)). The next test therefore needs responses to stimulation recorded together with experience reports.
3. **High-dose psychedelic** data with reports, for the disordered end of the curve.
4. **A short preprint** with what was confirmed, what failed and what remains open.

## Credits

Each dataset's authors, source and license are listed in [`data/README.md`](data/README.md). Scientific references are in [`docs/marco_en.md`](docs/marco_en.md).

## License

Code: MIT. Each dataset keeps its own license (see [`data/README.md`](data/README.md)).
