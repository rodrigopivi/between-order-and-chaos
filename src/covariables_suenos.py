"""F and ρ against known confounds in N2 sleep (DREAM, Tononi Serial Awakenings).

Follows preregistro/osf_covariables_borrador.md. The plan was published in this
repository before any covariate was computed, but it was not filed in an
independent registry, so these results are labeled exploratory.

Covariates, on the same 20 s window as the earlier analysis (22 to 2 s before
the end of each recording, scalp channels with z > 0, same artifact rules):
- delta: log10 of 1-4 Hz power over 1-45 Hz power (Welch, 4 s Hann, 50%
  overlap), averaged across scalp channels; 250 Hz, 0.5-45 Hz, average reference.
- exponent: aperiodic exponent, FOOOF/specparam algorithm (fooof 1.1.0, the
  stable release; specparam is its new name and had no stable release),
  fixed mode, 2-40 Hz, peak width 1-8 Hz, at most 6 peaks, on the
  channel-averaged spectrum. Fits with R^2 < 0.90 are excluded.
- muscle: log10 mean power at 70-110 Hz over the quarter of scalp channels
  with the lowest z; 500 Hz data, 0.5-120 Hz, average reference.
F and ρ are taken unchanged from results/suenos_resultados.csv (frozen code).

Models: GEE logistic, experience (1) vs none (0), clustered by subject,
exchangeable correlation; predictors centered within subject and standardized.
One model for F, one for ρ. One-sided Wald test of the F or ρ coefficient > 0,
Holm correction across the two.

Usage: python src/covariables_suenos.py
"""
import os
import warnings
import numpy as np
import pandas as pd
import mne
from scipy.signal import welch
from scipy.stats import norm
import statsmodels.api as sm
from fooof import FOOOF

warnings.filterwarnings("ignore")
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get("DREAM_DATOS", os.path.join(AQUI, "..", "data", "dream", "Tononi Serial Awakenings"))
RES = os.environ.get("RESULTADOS", os.path.join(AQUI, "..", "results"))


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
zs = np.array([COORD[k][2] for k in CUERO])
BORDE = [k for k in CUERO if COORD[k][2] <= np.quantile(zs, 0.25)]


def ventana(archivo):
    raw = mne.io.read_raw_edf(archivo, preload=True, verbose=False)
    raw.pick([c for c in CUERO if c in raw.ch_names])
    fin = raw.n_times / raw.info["sfreq"]
    raw.crop(fin - 22, fin - 2)
    return raw


def covariables(archivo):
    raw0 = ventana(archivo)
    # 250 Hz, 0.5-45 Hz: same preprocessing and artifact rule as F and rho
    r = raw0.copy().resample(250.0, verbose=False).filter(0.5, 45, verbose=False)
    X = r.get_data()
    buenos = np.ptp(X, axis=1) <= 500e-6
    if buenos.mean() < 0.75:
        return None
    nombres = [n for n, b in zip(r.ch_names, buenos) if b]
    X = X[buenos]
    X = X - X.mean(axis=0, keepdims=True)
    f, P = welch(X, fs=250.0, window="hann", nperseg=1000, noverlap=500, axis=1)
    banda = lambda a, b: P[:, (f >= a) & (f <= b)].mean(axis=1)
    delta = float(np.mean(np.log10(banda(1, 4) / banda(1, 45))))
    fm = FOOOF(peak_width_limits=[1, 8], max_n_peaks=6, aperiodic_mode="fixed", verbose=False)
    fm.fit(f, P.mean(axis=0), [2, 40])
    exponente = float(fm.get_params("aperiodic_params", "exponent"))
    r2 = float(fm.get_params("r_squared"))
    # muscle: 500 Hz, 0.5-120 Hz, average reference, same good channels
    m = raw0.copy()
    if m.info["sfreq"] != 500.0:
        m.resample(500.0, verbose=False)
    m.filter(0.5, 120, verbose=False)
    Y = m.get_data()
    idx = {n: i for i, n in enumerate(m.ch_names)}
    Y = Y[[idx[n] for n in nombres]]
    Y = Y - Y.mean(axis=0, keepdims=True)
    borde = [i for i, n in enumerate(nombres) if n in BORDE]
    f2, P2 = welch(Y[borde], fs=500.0, window="hann", nperseg=2000, noverlap=1000, axis=1)
    musculo = float(np.log10(P2[:, (f2 >= 70) & (f2 <= 110)].mean()))
    return {"delta": delta, "exponente": exponente, "r2_fooof": r2, "musculo": musculo,
            "canales_borde": len(borde)}


def calcular():
    d = pd.read_csv(os.path.join(RES, "suenos_resultados.csv"))
    filas = []
    for i, a in enumerate(d.archivo):
        c = covariables(f"{BASE}/Data/PSG/{a}")
        if c is None:
            continue
        c["archivo"] = a
        filas.append(c)
        if (i + 1) % 25 == 0:
            print(f"{i + 1} de {len(d)}", flush=True)
    cov = pd.DataFrame(filas)
    out = d.merge(cov, on="archivo", how="left")
    out.to_csv(os.path.join(RES, "covariables_suenos.csv"), index=False)
    return out


def modelos(df):
    n0 = len(df)
    df = df[df.exp.isin([0, 2])].copy()
    n1 = len(df)
    df = df.dropna(subset=["delta", "exponente", "musculo"])
    malos = int((df.r2_fooof < 0.90).sum())
    df = df[df.r2_fooof >= 0.90].copy()
    df["y"] = (df.exp == 2).astype(int)
    cols = ["F", "rho", "delta", "exponente", "musculo"]
    for c in cols:
        df[c + "_z"] = df[c] - df.groupby("sujeto")[c].transform("mean")
        df[c + "_z"] = df[c + "_z"] / df[c + "_z"].std()
    print(f"Awakenings: {n0} in total, {n1} with or without experience, "
          f"{malos} excluded for FOOOF R^2 < 0.90, {len(df)} analyzed "
          f"({int(df.y.sum())} with experience), {df.sujeto.nunique()} subjects")
    filas = []
    for clave in ["F", "rho"]:
        X = sm.add_constant(df[[clave + "_z", "delta_z", "exponente_z", "musculo_z"]])
        g = sm.GEE(df.y, X, groups=df.sujeto, family=sm.families.Binomial(),
                   cov_struct=sm.cov_struct.Exchangeable()).fit()
        for v in X.columns[1:]:
            b, se = g.params[v], g.bse[v]
            filas.append({"modelo": clave, "variable": v.replace("_z", ""), "coef": b, "se": se,
                          "z": b / se, "p_dos_colas": 2 * norm.sf(abs(b / se)),
                          "p_una_cola": norm.sf(b / se)})
    t = pd.DataFrame(filas)
    prim = t[t.variable == t.modelo].sort_values("p_una_cola").copy()
    prim["p_holm"] = np.minimum(1, np.maximum.accumulate(prim.p_una_cola.values * np.array([2, 1])))
    t = t.merge(prim[["modelo", "variable", "p_holm"]], on=["modelo", "variable"], how="left")
    t.to_csv(os.path.join(RES, "covariables_modelos.csv"), index=False)
    print(t.round(4).to_string(index=False))
    # secondary, exploratory: each covariate alone
    for c in ["delta", "exponente", "musculo"]:
        X = sm.add_constant(df[[c + "_z"]])
        g = sm.GEE(df.y, X, groups=df.sujeto, family=sm.families.Binomial(),
                   cov_struct=sm.cov_struct.Exchangeable()).fit()
        print(f"Exploratory, {c} alone: coef {g.params.iloc[1]:+.3f}, two-sided p {g.pvalues.iloc[1]:.4f}")
    print("Within-subject correlations:")
    print(df[[c + "_z" for c in cols]].corr().round(2).to_string())


if __name__ == "__main__":
    ruta = os.path.join(RES, "covariables_suenos.csv")
    df = pd.read_csv(ruta) if os.path.exists(ruta) and os.environ.get("RECALCULAR") != "1" else calcular()
    modelos(df)
