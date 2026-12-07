"""Differentiation beyond the spectrum: phase-randomized surrogates.

Follows preregistro/plan_sustitutos.md (published before computing; exploratory).

For each window: 5 multivariate phase-randomized surrogates (same random phases
for all channels, seeds 0-4), which keep every channel's power spectrum and the
cross-spectra. F_beyond = F(real) - mean F(surrogates); same for rho.

DREAM: same window and preprocessing as analizar_suenos.py, on its fixed set of
32 scalp channels (SUB_I). Ketamine: published 8 s epochs, 62 channels.

Usage: python src/sustitutos.py   (env: DREAM_DATOS, KETAMINA_DATOS, RESULTADOS)
"""
import glob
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
from medidas_kf import rho          # noqa: E402
from analizar_hmc import tasa_F     # noqa: E402

RES = os.environ.get("RESULTADOS", os.path.join(AQUI, "..", "results"))
DREAM = os.environ.get("DREAM_DATOS", os.path.join(AQUI, "..", "data", "dream", "Tononi Serial Awakenings"))
KET = os.environ.get("KETAMINA_DATOS", os.path.join(AQUI, "..", "data", "ketamina", "Farnes_et_al_PLOS_ONE_Dryad"))
N_SUST = 5


def sustituto(X, semilla):
    """Multivariate phase randomization: same random phases for every channel."""
    n = X.shape[1]
    Z = np.fft.rfft(X, axis=1)
    fases = np.random.default_rng(semilla).uniform(0, 2 * np.pi, Z.shape[1])
    fases[0] = 0.0
    if n % 2 == 0:
        fases[-1] = 0.0
    return np.fft.irfft(Z * np.exp(1j * fases)[None, :], n=n, axis=1)


def medir(X, fs):
    F0, r0 = tasa_F(X, fs), rho(X, fs)[0]
    Fs, rs = [], []
    for s in range(N_SUST):
        Y = sustituto(X, s)
        Fs.append(tasa_F(Y, fs))
        rs.append(rho(Y, fs)[0])
    return {"F": F0, "F_sust": float(np.mean(Fs)), "F_mas_alla": F0 - float(np.mean(Fs)),
            "rho": r0, "rho_sust": float(np.mean(rs)), "rho_mas_alla": r0 - float(np.mean(rs))}


def dream():
    txt = open(f"{DREAM}/Data/HydroCelGSN256v10.sfp").read().replace("\r", "\n")
    coord = {p.split()[0]: tuple(map(float, p.split()[1:])) for p in txt.split("\n") if len(p.split()) == 4}
    cuero = [k for k, (x, y, z) in coord.items() if z > 0]
    sub = sorted(np.random.default_rng(0).choice(cuero, 32, replace=False).tolist())
    rec = pd.read_csv(f"{DREAM}/Records.csv")
    rec.columns = [c.strip() for c in rec.columns]
    rec = rec.rename(columns={rec.columns[3]: "exp"})
    filas = []
    for i, r in rec.iterrows():
        raw = mne.io.read_raw_edf(f"{DREAM}/Data/PSG/{r.Filename}", preload=True, verbose=False)
        raw.pick([c for c in cuero if c in raw.ch_names])
        fin = raw.n_times / raw.info["sfreq"]
        raw.crop(fin - 22, fin - 2)
        raw.resample(250.0, verbose=False)
        raw.filter(0.5, 45, verbose=False)
        X = raw.get_data()
        buenos = np.ptp(X, axis=1) <= 500e-6
        if buenos.mean() < 0.75:
            continue
        nombres = [n for n, b in zip(raw.ch_names, buenos) if b]
        X = X[buenos]
        X = X - X.mean(axis=0, keepdims=True)
        idx = {n: k for k, n in enumerate(nombres)}
        Xs = X[[idx[c] for c in sub if c in idx]]
        m = medir(Xs, 250.0)
        m.update({"archivo": r.Filename, "sujeto": r["Subject ID"], "exp": r.exp})
        filas.append(m)
        if (i + 1) % 25 == 0:
            print(f"DREAM {i + 1} de {len(rec)}", flush=True)
    df = pd.DataFrame(filas)
    df.to_csv(os.path.join(RES, "sustitutos_suenos.csv"), index=False)
    return df


def ketamina():
    filas = []
    for suj in sorted({os.path.basename(p)[:3] for p in glob.glob(f"{KET}/spontaneous/*.set")}):
        archivos = sorted(glob.glob(f"{KET}/spontaneous/{suj}_*.set"),
                          key=lambda p: int(os.path.basename(p).split("_")[2][:4]))
        for n, p in enumerate(archivos):
            # Per the dataset readme: first two recordings are wake, last two ketamine.
            cond = "Vigilia" if n < 2 else "Ketamina"
            ojos = "cerrados" if re.search(r"clos|cloed", p, re.I) else "abiertos"
            try:
                ep = mne.read_epochs_eeglab(p, verbose=False)
                fs, datos = ep.info["sfreq"], ep.get_data()
            except Exception:
                crudo = np.fromfile(p.replace(".set", ".fdt"), dtype="<f4")
                fs, datos = 250.0, crudo.reshape((62, 2000, -1), order="F").transpose(2, 0, 1)
            for k, X in enumerate(datos):
                m = medir(X, fs)
                m.update({"sujeto": suj, "condicion": cond, "ojos": ojos, "epoca": k})
                filas.append(m)
        print("ketamina sujeto", suj, flush=True)
    df = pd.DataFrame(filas)
    df.to_csv(os.path.join(RES, "sustitutos_ketamina.csv"), index=False)
    return df


def pruebas(d, k):
    filas = []
    s = d[d.exp.isin([0, 2])].groupby(["sujeto", "exp"])[["F_mas_alla", "rho_mas_alla"]].mean().unstack().dropna()
    for nombre, col in [("S1", "F_mas_alla"), ("S2", "rho_mas_alla")]:
        dif = s[col][2] - s[col][0]
        filas.append({"prediccion": nombre, "medida": col, "contraste": "experiencia - sin experiencia",
                      "sujetos_mayor": int((dif > 0).sum()), "sujetos": len(dif),
                      "dif_media": dif.mean(), "p": wilcoxon(dif, alternative="greater").pvalue})
    t = k.groupby(["sujeto", "condicion"])[["F_mas_alla", "rho_mas_alla"]].mean().unstack()
    for nombre, col in [("S3", "F_mas_alla"), ("S4", "rho_mas_alla")]:
        dif = t[col]["Ketamina"] - t[col]["Vigilia"]
        filas.append({"prediccion": nombre, "medida": col, "contraste": "ketamina - vigilia",
                      "sujetos_mayor": int((dif > 0).sum()), "sujetos": len(dif),
                      "dif_media": dif.mean(), "p": wilcoxon(dif, alternative="greater").pvalue})
    out = pd.DataFrame(filas)
    orden = np.argsort(out.p.values)
    holm = np.empty(len(out))
    acum = 0.0
    for rango, i in enumerate(orden):
        acum = max(acum, min(1.0, (len(out) - rango) * out.p.values[i]))
        holm[i] = acum
    out["p_holm"] = holm
    out.to_csv(os.path.join(RES, "sustitutos_pruebas.csv"), index=False)
    print(out.round(4).to_string(index=False))
    print("\nMean surrogate share of F (DREAM):", round((d.F_sust / d.F).mean(), 3),
          "| ketamine:", round((k.F_sust / k.F).mean(), 3))


if __name__ == "__main__":
    def cargar(nombre, funcion):
        ruta = os.path.join(RES, nombre)
        return pd.read_csv(ruta) if os.path.exists(ruta) and os.environ.get("RECALCULAR") != "1" else funcion()
    k = cargar("sustitutos_ketamina.csv", ketamina)
    d = cargar("sustitutos_suenos.csv", dream)
    pruebas(d, k)
