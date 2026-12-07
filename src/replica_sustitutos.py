"""Replication of the N2 hint (F beyond the spectrum) in new DREAM datasets.

Follows the section "Replication in new data" of preregistro/plan_sustitutos.md,
published before these datasets were downloaded. Exploratory (no independent
registry), single primary test R1.

Each dataset folder must contain Records.csv and Data/PSG/*.edf in the DREAM
format (Experience: 0 none, 1 without recall, 2 experience; Last sleep stage:
2 = N2).

Usage: python src/replica_sustitutos.py "<dataset folder>" [...]
       (env: RESULTADOS)
"""
import os
import re
import sys
import warnings
import numpy as np
import pandas as pd
import mne
from scipy.stats import wilcoxon

warnings.filterwarnings("ignore")
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from sustitutos import medir  # noqa: E402  (same surrogates and frozen F, rho)

RES = os.environ.get("RESULTADOS", os.path.join(AQUI, "..", "results"))
NO_EEG = re.compile(r"eog|emg|ecg|ekg|loc|roc|chin|eye|resp|sao2|spo2|pulse|leg|snore|flow|thor|abd", re.I)


def ventana(archivo):
    raw = mne.io.read_raw_edf(archivo, preload=True, verbose=False)
    eeg = [c for c, t in zip(raw.ch_names, raw.get_channel_types()) if t == "eeg" and not NO_EEG.search(c)]
    if len(eeg) > 32:
        eeg = sorted(np.random.default_rng(0).choice(sorted(eeg), 32, replace=False).tolist())
    raw.pick(eeg)
    fin = raw.n_times / raw.info["sfreq"]
    if fin < 22:
        return None
    raw.crop(fin - 22, fin - 2)
    raw.resample(250.0, verbose=False)
    raw.filter(0.5, 45, verbose=False)
    X = raw.get_data()
    buenos = np.ptp(X, axis=1) <= 500e-6
    if buenos.mean() < 0.75:
        return None
    X = X[buenos]
    return X - X.mean(axis=0, keepdims=True)


def conjunto(carpeta):
    nombre = os.path.basename(os.path.normpath(carpeta))
    rec = pd.read_csv(os.path.join(carpeta, "Records.csv"))
    rec.columns = [c.strip() for c in rec.columns]
    rec = rec[(rec["Last sleep stage"].astype(str) == "2") & (rec["Experience"].astype(str).isin(["0", "2"]))]
    ambos = rec.groupby("Subject ID")["Experience"].agg(lambda x: set(x.astype(str)) >= {"0", "2"})
    rec = rec[rec["Subject ID"].isin(ambos[ambos].index)]
    filas = []
    for _, r in rec.iterrows():
        ruta = os.path.join(carpeta, "Data", "PSG", r.Filename)
        if not os.path.exists(ruta):
            continue
        X = ventana(ruta)
        if X is None:
            continue
        m = medir(X, 250.0)
        m.update({"conjunto": nombre, "archivo": r.Filename, "sujeto": f"{nombre}:{r['Subject ID']}",
                  "exp": int(r["Experience"]), "canales": X.shape[0]})
        filas.append(m)
    print(f"{nombre}: {len(filas)} awakenings analyzed from {len(rec)} eligible", flush=True)
    return pd.DataFrame(filas)


def prueba(df, col, etiqueta):
    s = df.groupby(["sujeto", "exp"])[col].mean().unstack().dropna()
    dif = s[2] - s[0]
    p = wilcoxon(dif, alternative="greater").pvalue
    return {"prueba": etiqueta, "medida": col, "sujetos_mayor": int((dif > 0).sum()),
            "sujetos": len(dif), "dif_media": dif.mean(), "p_una_cola": p}


if __name__ == "__main__":
    df = pd.concat([conjunto(c) for c in sys.argv[1:]], ignore_index=True)
    df.to_csv(os.path.join(RES, "replica_sustitutos.csv"), index=False)
    filas = [prueba(df, "F_mas_alla", "R1 (primary): pooled")]
    for c, g in df.groupby("conjunto"):
        filas.append(prueba(g, "F_mas_alla", f"secondary: {c}"))
    for col in ["rho_mas_alla", "F", "rho"]:
        filas.append(prueba(df, col, "secondary: pooled"))
    out = pd.DataFrame(filas)
    out.to_csv(os.path.join(RES, "replica_sustitutos_pruebas.csv"), index=False)
    print(out.round(4).to_string(index=False))
