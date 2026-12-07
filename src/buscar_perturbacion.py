"""Do the open DREAM recordings capture the awakening sound?

The awakening alarm is a brief sound presented while the person is still
asleep. If a recording kept the first second after it, the brain's response to
that sound would be a natural perturbation recorded just before each report,
a rough stand-in for a perturbational measure without TMS.

This script checks, for each dataset, (1) whether the EDF files carry
annotations or event markers and (2) whether the amplitude in the last seconds
shows a time-locked jump. A sound-evoked response would show up as a jump in
the last bins relative to the preceding seconds.

Usage: python src/buscar_perturbacion.py "<dataset folder>" [...]
       (env: RESULTADOS)
"""
import glob
import os
import sys
import warnings
import numpy as np
import pandas as pd
import mne

warnings.filterwarnings("ignore")
AQUI = os.path.dirname(os.path.abspath(__file__))
RES = os.environ.get("RESULTADOS", os.path.join(AQUI, "..", "results"))
CENTRALES = ("CZ", "C3", "C4", "FZ", "PZ")
SEG, BIN, CADA = 8.0, 0.25, 4   # last 8 s, 250 ms bins, every 4th file


def perfil(archivo):
    raw = mne.io.read_raw_edf(archivo, preload=False, verbose=False)
    eeg = [c for c, t in zip(raw.ch_names, raw.get_channel_types()) if t == "eeg"]
    centrales = [c for c in eeg if c.split("-")[0].upper() in CENTRALES]
    repartidos = eeg[:: max(1, len(eeg) // 8)]  # high-density nets without 10-20 names
    candidatos = list(dict.fromkeys(centrales + repartidos))
    sf, n = raw.info["sfreq"], raw.n_times
    x = raw.get_data(picks=candidatos, start=max(0, n - int(SEG * sf)), stop=n) * 1e6
    x = x[x.std(axis=1) > 1e-3][:4]  # drop flat channels (e.g. the reference)
    x = x - np.median(x, axis=1, keepdims=True)
    b = int(round(BIN * sf))
    k = x.shape[1] // b * b
    return np.abs(x[:, -k:]).reshape(len(x), -1, b).mean(axis=(0, 2)), len(raw.annotations)


def main(carpetas):
    filas = []
    for c in carpetas:
        archivos = sorted(glob.glob(os.path.join(c, "Data", "**", "*.edf"), recursive=True))
        perfiles, anot = [], 0
        for a in archivos[::CADA]:
            p, n_an = perfil(a)
            perfiles.append(p)
            anot += n_an
        L = min(map(len, perfiles))
        P = np.median([p[-L:] for p in perfiles], axis=0)
        base = np.median(P[: -int(2 / BIN)])          # seconds -8 to -2
        salto = P[-int(2 / BIN):].max() / base        # largest bin in the last 2 s
        filas.append(dict(conjunto=os.path.basename(c.rstrip("/")), archivos=len(archivos),
                          revisados=len(perfiles), anotaciones=anot,
                          amplitud_base_uV=round(base, 2), salto_final=round(salto, 2),
                          perfil_uV=" ".join(f"{v:.1f}" for v in P)))
        print(filas[-1]["conjunto"], filas[-1]["revisados"], anot, filas[-1]["salto_final"])
    pd.DataFrame(filas).to_csv(os.path.join(RES, "fin_registros.csv"), index=False)


if __name__ == "__main__":
    main(sys.argv[1:])
