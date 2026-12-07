"""
Experiencia reportada en sueño N2 (DREAM, Tononi Serial Awakenings).
Parámetros fijados en el documento antes de calcular.
"""

import glob
import os
import numpy as np
import pandas as pd
import mne
from scipy.stats import wilcoxon, spearmanr
from medidas_kf import integracion, rho
from analizar_hmc import tasa_F

BASE = os.environ.get("DREAM_DATOS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "dream", "Tononi Serial Awakenings"))
RESULTADOS = os.environ.get("RESULTADOS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results"))
FS = 250.0


def coordenadas():
    txt = open(f"{BASE}/Data/HydroCelGSN256v10.sfp").read().replace("\r", "\n")
    c = {}
    for linea in txt.split("\n"):
        p = linea.split()
        if len(p) == 4:
            c[p[0]] = tuple(map(float, p[1:]))
    return c


COORD = coordenadas()
CUERO = [k for k, (x, y, z) in COORD.items() if z > 0]
POST = [k for k in CUERO if COORD[k][1] < -3]
ANT = [k for k in CUERO if COORD[k][1] > 3]
SUB_I = sorted(np.random.default_rng(0).choice(CUERO, 32, replace=False).tolist())


def procesar(archivo):
    raw = mne.io.read_raw_edf(archivo, preload=True, verbose=False)
    raw.pick([c for c in CUERO if c in raw.ch_names])
    fin = raw.n_times / raw.info["sfreq"]
    raw.crop(fin - 22, fin - 2)
    raw.resample(FS, verbose=False)
    raw.filter(0.5, 45, verbose=False)
    X = raw.get_data()
    buenos = np.ptp(X, axis=1) <= 500e-6
    if buenos.mean() < 0.75:
        return None
    nombres = [n for n, b in zip(raw.ch_names, buenos) if b]
    X = X[buenos]
    X = X - X.mean(axis=0, keepdims=True)              # referencia promedio
    idx = {n: i for i, n in enumerate(nombres)}
    sel = lambda L: X[[idx[c] for c in L if c in idx]]
    r, h, s = rho(X, FS)
    return {"F": tasa_F(X, FS), "rho": r,
            "F_post": tasa_F(sel(POST), FS), "F_ant": tasa_F(sel(ANT), FS),
            "I": float(integracion(sel(SUB_I))), "canales": int(buenos.sum())}


def main():
    rec = pd.read_csv(f"{BASE}/Records.csv")
    rec.columns = [c.strip() for c in rec.columns]
    rec = rec.rename(columns={rec.columns[3]: "exp"})
    add = pd.read_csv(f"{BASE}/Data/AdditionalData.csv")
    add.columns = ["Filename", "case", "suj", "percepcion", "pensamiento", "duracion"]
    filas = []
    for _, r in rec.iterrows():
        res = procesar(f"{BASE}/Data/PSG/{r.Filename}")
        if res is None:
            print("descartado por artefactos:", r.Filename)
            continue
        res.update({"archivo": r.Filename, "sujeto": r["Subject ID"], "exp": r.exp})
        filas.append(res)
    df = pd.DataFrame(filas).merge(add[["Filename", "percepcion", "pensamiento"]],
                                   left_on="archivo", right_on="Filename", how="left")
    df.to_csv(os.path.join(RESULTADOS, "suenos_resultados.csv"), index=False)
    print(f"Despertares analizados: {len(df)} de {len(rec)}")
    print(df.groupby("exp")[["F", "rho", "I", "F_post", "F_ant"]].mean().round(3))

    sub = df[df.exp.isin([0, 2])]
    t = sub.groupby(["sujeto", "exp"])[["F", "rho", "F_post", "F_ant"]].mean().unstack().dropna()
    n = len(t)
    for col, nombre in [("F", "P1  F"), ("rho", "P2  rho")]:
        dif = t[col][2] - t[col][0]
        print(f"{nombre}: con experiencia mayor en {(dif > 0).sum()} de {n}, "
              f"p = {wilcoxon(dif, alternative='greater').pvalue:.4f}")
    dpost = t["F_post"][2] - t["F_post"][0]
    dant = t["F_ant"][2] - t["F_ant"][0]
    print(f"P4  efecto posterior mayor que anterior en {(dpost > dant).sum()} de {n}, "
          f"p = {wilcoxon(dpost - dant, alternative='greater').pvalue:.4f}")

    ce = df[df.exp == 2].dropna(subset=["percepcion", "pensamiento"]).copy()
    ce["intensidad"] = ce.percepcion + ce.pensamiento
    ce["F_c"] = ce.F - ce.groupby("sujeto").F.transform("mean")
    ce["int_c"] = ce.intensidad - ce.groupby("sujeto").intensidad.transform("mean")
    r_s, p = spearmanr(ce.F_c, ce.int_c)
    print(f"P3  Spearman(F, intensidad) dentro de sujeto: r = {r_s:.3f}, "
          f"p unilateral = {p / 2 if r_s > 0 else 1 - p / 2:.4f}, n = {len(ce)}")


if __name__ == "__main__":
    main()
