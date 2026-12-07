"""Ketamine vs wake: does the rise in F and ρ survive known spectral confounds?

Exploratory, not preregistered; added after an external review.

The published spontaneous recordings were cleaned with ICA and are low-pass
filtered near 45 Hz (power above 60 Hz is about 1000 times lower), so the
70-110 Hz muscle index used for the dream data cannot be computed here. As an
approximate stand-in, high-frequency relative power (30-45 Hz over 1-45 Hz) is
used; it mixes muscle and neural gamma activity.

Per 8 s epoch (250 Hz, 62 channels, average reference as published):
- F and ρ with the frozen code (analizar_hmc.tasa_F, medidas_kf.rho).
- delta: log10 of 1-4 Hz over 1-45 Hz power (Welch, 2 s Hann, 50% overlap),
  averaged across channels.
- exponent: FOOOF aperiodic exponent, fixed mode, 2-40 Hz, on the
  channel-averaged spectrum.
- high: log10 of 30-45 Hz over 1-45 Hz power, averaged across channels.

Model: GEE (Gaussian), F or ρ as outcome, condition (ketamine = 1), eyes,
and the three covariates as predictors, clustered by subject, exchangeable
correlation. Covariates are standardized.

Usage: python src/covariables_ketamina.py
"""
import glob
import os
import re
import warnings
import numpy as np
import pandas as pd
import mne
from scipy.signal import welch
import statsmodels.api as sm
from fooof import FOOOF

warnings.filterwarnings("ignore")
AQUI = os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0, AQUI)
from medidas_kf import rho          # noqa: E402
from analizar_hmc import tasa_F     # noqa: E402

BASE = os.environ.get("KETAMINA_DATOS", os.path.join(AQUI, "..", "data", "ketamina", "Farnes_et_al_PLOS_ONE_Dryad"))
RES = os.environ.get("RESULTADOS", os.path.join(AQUI, "..", "results"))


def leer(p):
    try:
        ep = mne.read_epochs_eeglab(p, verbose=False)
        return ep.info["sfreq"], ep.get_data()
    except Exception:
        crudo = np.fromfile(p.replace(".set", ".fdt"), dtype="<f4")
        return 250.0, crudo.reshape((62, 2000, -1), order="F").transpose(2, 0, 1)


def calcular():
    filas = []
    for suj in sorted({os.path.basename(p)[:3] for p in glob.glob(f"{BASE}/spontaneous/*.set")}):
        archivos = sorted(glob.glob(f"{BASE}/spontaneous/{suj}_*.set"),
                          key=lambda p: int(os.path.basename(p).split("_")[2][:4]))
        for n, p in enumerate(archivos):
            # Per the dataset readme: first two recordings are wake, last two ketamine.
            cond = "Vigilia" if n < 2 else "Ketamina"
            ojos = "cerrados" if re.search(r"clos|cloed", p, re.I) else "abiertos"
            fs, datos = leer(p)
            for k, X in enumerate(datos):
                r, _, _ = rho(X, fs)
                f, P = welch(X, fs=fs, window="hann", nperseg=int(2 * fs), noverlap=int(fs), axis=1)
                banda = lambda a, b: P[:, (f >= a) & (f <= b)].mean(axis=1)
                tot = banda(1, 45)
                fm = FOOOF(peak_width_limits=[1, 8], max_n_peaks=6, aperiodic_mode="fixed", verbose=False)
                fm.fit(f, P.mean(axis=0), [2, 40])
                filas.append({"sujeto": suj, "condicion": cond, "ojos": ojos, "epoca": k,
                              "F": tasa_F(X, fs), "rho": r,
                              "delta": float(np.mean(np.log10(banda(1, 4) / tot))),
                              "exponente": float(fm.get_params("aperiodic_params", "exponent")),
                              "r2_fooof": float(fm.get_params("r_squared")),
                              "alta": float(np.mean(np.log10(banda(30, 45) / tot)))})
        print("sujeto", suj, flush=True)
    df = pd.DataFrame(filas)
    df.to_csv(os.path.join(RES, "covariables_ketamina.csv"), index=False)
    return df


def modelos(df):
    df = df.copy()
    df["ket"] = (df.condicion == "Ketamina").astype(int)
    df["cerr"] = (df.ojos == "cerrados").astype(int)
    for c in ["delta", "exponente", "alta"]:
        df[c + "_z"] = (df[c] - df[c].mean()) / df[c].std()
    print(f"Epochs: {len(df)}, subjects: {df.sujeto.nunique()}")
    # Do the covariates themselves change with ketamine? (subject means)
    m = df.groupby(["sujeto", "condicion"])[["F", "rho", "delta", "exponente", "alta"]].mean().unstack()
    from scipy.stats import wilcoxon
    for c in ["delta", "exponente", "alta"]:
        d = m[c]["Ketamina"] - m[c]["Vigilia"]
        print(f"{c}: ketamine - wake mean {d.mean():+.3f}, up in {(d > 0).sum()}/10, "
              f"two-sided Wilcoxon p = {wilcoxon(d).pvalue:.4f}")
    filas = []
    for y in ["F", "rho"]:
        for nombre, cols in [("sin covariables", ["ket", "cerr"]),
                             ("con covariables", ["ket", "cerr", "delta_z", "exponente_z", "alta_z"])]:
            X = sm.add_constant(df[cols])
            g = sm.GEE(df[y], X, groups=df.sujeto, family=sm.families.Gaussian(),
                       cov_struct=sm.cov_struct.Exchangeable()).fit()
            filas.append({"medida": y, "modelo": nombre, "efecto_ketamina": g.params["ket"],
                          "se": g.bse["ket"], "p_dos_colas": g.pvalues["ket"]})
    t = pd.DataFrame(filas)
    t.to_csv(os.path.join(RES, "covariables_ketamina_modelos.csv"), index=False)
    print(t.round(4).to_string(index=False))


if __name__ == "__main__":
    ruta = os.path.join(RES, "covariables_ketamina.csv")
    df = pd.read_csv(ruta) if os.path.exists(ruta) and os.environ.get("RECALCULAR") != "1" else calcular()
    modelos(df)
