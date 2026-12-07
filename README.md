# Differentiation framework: a testable model of experience

[Español](README.es.md)

**Experience may depend on how a brain differentiates: not too ordered, not too random, and actually flowing.** This repository holds a philosophical framework turned into measurable predictions, the code that tests them on open EEG data, and every result, including the ones that failed.

> Status, 6 December 2026: two parts of the model are supported across four independent datasets. The central claim is **not yet tested**.

## Where it comes from

This did not start with the brain. It started as a general picture in which information, space, time and experience are aspects of one principle, **differentiation**: information is difference, space is the field of relations between what is differentiated, time is the local flow of differentiation, and experience is differentiation seen from the inside. Ideas from physics, information theory, complexity science, neuroscience, philosophy of mind and a contemplative tradition converge on it. After four rounds of objections, part of that picture took a measurable form, and the brain is the first place where it can be tested. The broader claims about space, time and reality remain philosophical: the data here do not test them.

## The idea in one formula

```
X = K(ρ) × F
```

| Symbol | What it means | How it is measured |
| --- | --- | --- |
| **X** | Intensity of experience: how much experience there is at a moment, how rich and vivid it is (not how emotional) | Only indirectly, as an ordinal measure: whether people report an experience on awakening (yes / without recall / no) and how they rate perception and thought (0–10) |
| **F** | Rate of differentiation: how many new states the brain produces per second | Lempel-Ziv rate of the EEG, in bits/s |
| **ρ** | Position between total order (0) and total disorder (1) | Weighted permutation entropy × (1 − global synchrony) |
| **K** | Integrated coherence: a response that is both widespread and varied | Response to a TMS pulse: integration × differentiation |

**How X is quantified.** In theory, X has the units of F: K is unitless between 0 and 1, so X = K · F is coherent differentiation in bits per second. Dividing by the energy ceiling, X / F_max, would place it between 0 and 1. In practice, experience cannot be read off the brain on that scale. What we can measure is ordinal: whether there was an experience and how rich people rate it. So the tests never compare raw numbers between X and K · F. They ask whether the order holds: within the same person, are F, ρ and K higher when experience is present or richer? That is why the analyses use within-subject rank tests and correlations. Testing the exact multiplicative form will need conjoint measurement, which checks whether an ordinal X is a monotonic function of K · F.

The model predicts that experience fades at **both** extremes: when the brain is too ordered (deep sleep, or pathological hypersynchrony) and when it is too random, and peaks in between.

## Where the evidence stands

**In short:** two of the model's ingredients behave as predicted across four independent datasets. The third is promising but not yet tested against experience. The central formula has not been tested, because the data it needs do not exist openly yet.

- **F, the rate of differentiation: supported.** It drops from wake to deep sleep in every subject tested (42 of 42). It rises on ketamine (8 of 10), is a little higher just before people report a dream (28 of 39), and tracks how intense that experience was rated (r = 0.22).
- **ρ, the position between order and disorder: supported.** A prediction written before seeing the data held in 24 of 25 new subjects: lowest in deep sleep, with REM sleep, when the most vivid dreams happen, above it. It rises on ketamine (10 of 10) and is higher before dream reports (25 of 39).
- **K, integrated coherence: promising.** On simulated networks it is low when parts are disconnected or all identical, and high when they are modular. On ketamine it stays stable, as predicted. It has not yet been measured alongside reports of experience.
- **X = K(ρ) · F, the central claim: not tested.** It needs brain stimulation (TMS-EEG) recorded together with experience reports. We are looking for such data.
- **The inverted U: half tested.** Sleep moves ρ toward order and ketamine toward disorder, but there is no experience data yet at the disordered end.
- **The broader picture** (information, space, time and the nature of reality): philosophical. The data here do not test it.

### In detail

| Component | Status | Evidence |
| --- | --- | --- |
| **F** | Supported | Wake > deep sleep in 5/5 (Sleep-EDF) and 37/37 subjects (HMC); rises on ketamine in 8/10; higher before dream reports in 28/39 and tracks rated intensity (r = 0.22) |
| **ρ** | Supported | Lowest in N3 with REM above it in 24/25 new subjects (predicted in advance); rises on ketamine in 10/10; higher before dream reports in 25/39 |
| **K (perturbational)** | Promising | Passes a synthetic benchmark (low for disconnected and for identical networks, high for modular ones); stable on ketamine as predicted; no link to experience tested yet |
| **X = K × F** | Not tested | Needs TMS-EEG recorded together with experience reports |
| **Inverted U** | Partial | Sleep moves ρ toward order and ketamine toward disorder, but there is no experience data at the disordered end |
| **Competing model I × F** | Not ruled out | Its result flips with the electrode montage |
| **Spectral slope as ρ** | Rejected | Places REM, the dreaming stage, at the ordered extreme |

### Caveats

- F largely replicates known findings on Lempel-Ziv complexity in sleep and anesthesia.
- F and ρ are strongly correlated (0.76 within subjects in the dream data), so they cannot yet be separated.
- Effects against reported experience are small: F is 3.6% higher before awakenings with experience.
- Predictions were time-stamped in a versioned document before analysis, not filed in a formal registry. See [`preregistro/`](preregistro/).

### Mistakes found and corrected

Documented in full in [`docs/marco_en.md`](docs/marco_en.md):

1. Two spontaneous measures of K did not reach zero at the ordered extreme.
2. An unstable normalization made independent channels look most complex.
3. A conclusion about I × F from 2 channels was withdrawn after testing 4.
4. A preregistered count briefly included two subjects that the rule excluded.
5. Ketamine files were first sorted by date instead of recording number, mixing conditions.

## Key results

**Reported experience in N2 sleep** (DREAM, 39 subjects, 287 awakenings; the table pools all awakenings, the figure averages per person first):

| Awakening type | F (bits/s) | ρ |
| --- | --- | --- |
| No experience (107) | 74.5 | 0.363 |
| Experience without recall (56) | 75.3 | 0.361 |
| Experience (124) | 77.2 | 0.368 |

![](figuras/experiencia_en.png)

**Ketamine vs wake** (TMS-EEG, 10 subjects): perturbational K 0.630 → 0.633 (no change), F 109 → 114 bits/s, ρ 0.39 → 0.45.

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

1. **TMS-EEG with experience reports**, to test K and the K × F interaction (about 20 subjects × 20 awakenings). We have asked research groups whether such data exist.
2. **Register the next analysis plan** on OSF before running it.
3. **Separate F from ρ**, by finding awakenings or states where they move in opposite directions.
4. **Propofol sedation** data with behavioral responsiveness.
5. **High-dose psychedelic** data with reports, for the disordered end of the curve.
6. **A short preprint** with what was confirmed, what failed and what remains open.

## Credits

Each dataset's authors, source and license are listed in [`data/README.md`](data/README.md). Scientific references are in [`docs/marco_en.md`](docs/marco_en.md).

## License

Code: MIT. Each dataset keeps its own license (see [`data/README.md`](data/README.md)).
