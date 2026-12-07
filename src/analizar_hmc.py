"""
Segunda prueba con datos reales: HMC Sleep Staging (PhysioNet), 4 canales de EEG.

Por época de 30 s:
  F   = tasa de diferenciación (Lempel-Ziv, bits/s), promedio de canales.
  I   = integración gaussiana entre los 4 canales.
  rho = exponente aperiódico: pendiente del espectro log-log entre 20 y 45 Hz
        (más empinado = más hacia el orden, según Gao y colaboradores, 2017).

Preguntas:
  1. ¿F replica el orden vigilia > N1 > N2 > N3 con más sujetos?
  2. ¿I·F vuelve a fallar con 4 canales?
  3. ¿rho ubica al REM cerca de la vigilia (experiencia rica) o cerca de N3?
     Si lo ubica junto a N3, el eje rho no sigue a la experiencia.

Uso: python analizar_hmc.py  (los EDF deben estar en la carpeta hmc/)
"""

import glob
import os
import numpy as np
import pandas as pd
import mne
from numba import njit
from scipy.signal import welch
from medidas_kf import integracion, rho as rho_nuevo

CARPETA = os.environ.get("HMC_CARPETA", os.path.join(os.path.dirname(os.path.abspath(__file__)), "hmc"))
CANALES = ["EEG F4-M1", "EEG C4-M1", "EEG O2-M1", "EEG C3-M2"]
EPOCA_S = 30
MAX_POR_ETAPA = 150
ETAPAS = {"Sleep stage W": "Vigilia", "Sleep stage N1": "N1", "Sleep stage N2": "N2",
          "Sleep stage N3": "N3", "Sleep stage R": "REM"}


@njit(cache=True)
def lz76_rapido(s):
    n = len(s)
    i, k, l, c, k_max = 0, 1, 1, 1, 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n:
                c += 1
                break
        else:
            if k > k_max:
                k_max = k
            i += 1
            if i == l:
                c += 1
                l += k_max
                if l + 1 > n:
                    break
                i, k, k_max = 0, 1, 1
            else:
                k = 1
    return c


def tasa_F(X, fs):
    tasas = []
    for x in X:
        b = (x > np.median(x)).astype(np.int8)
        n = len(b)
        tasas.append(min(lz76_rapido(b) * np.log2(n) / n, 1.0) * fs)
    return float(np.mean(tasas))


def pendiente(X, fs):
    f, p = welch(X, fs=fs, nperseg=int(4 * fs), axis=1)
    m = (f >= 20) & (f <= 45)
    lf = np.log10(f[m])
    return float(np.mean([np.polyfit(lf, np.log10(pi[m]), 1)[0] for pi in p]))


def analizar(edf, anot, rng):
    raw = mne.io.read_raw_edf(edf, preload=True, verbose=False)
    raw.pick(CANALES)
    raw.filter(0.5, 45, verbose=False)
    fs = raw.info["sfreq"]
    datos = raw.get_data()
    ann = mne.read_annotations(anot)
    epocas = [(a["onset"], ETAPAS[a["description"]]) for a in ann
              if a["description"] in ETAPAS]
    filas = []
    for et in set(e for _, e in epocas):
        de_et = [x for x in epocas if x[1] == et]
        k = min(MAX_POR_ETAPA, len(de_et))
        for j in rng.choice(len(de_et), k, replace=False):
            t, _ = de_et[j]
            a, b = int(t * fs), int((t + EPOCA_S) * fs)
            if b > datos.shape[1]:
                continue
            X = datos[:, a:b]
            if np.any(np.ptp(X, axis=1) > 500e-6):     # artefactos de amplitud
                continue
            filas.append({"etapa": et, "F": tasa_F(X, fs),
                          "I": float(integracion(X)), "rho": pendiente(X, fs),
                          **dict(zip(["rho2", "wpe", "sinc"], rho_nuevo(X, fs)))})
    return filas


def main():
    rng = np.random.default_rng(2026)
    todas = []
    for edf in sorted(glob.glob(os.path.join(CARPETA, "SN0??.edf"))):
        suj = os.path.basename(edf)[:5]
        filas = analizar(edf, edf.replace(".edf", "_sleepscoring.edf"), rng)
        for f in filas:
            f["sujeto"] = suj
        todas += filas
        print(suj, len(filas), "épocas", flush=True)
    df = pd.DataFrame(todas)
    df["IxF"] = df.I * df.F
    df.to_csv(os.environ.get("HMC_SALIDA", "hmc_epocas.csv"), index=False)
    orden = ["Vigilia", "REM", "N1", "N2", "N3"]
    por_suj = df.groupby(["sujeto", "etapa"])[["F", "I", "IxF", "rho", "rho2", "wpe", "sinc"]].mean()
    print("\nMedias entre sujetos (DE entre sujetos)")
    print(por_suj.groupby("etapa").agg(["mean", "std"]).reindex(orden).round(3).to_string())
    tabla = por_suj.unstack()
    print("\nSujetos con F(Vigilia) > F(N3):", int((tabla["F"]["Vigilia"] > tabla["F"]["N3"]).sum()),
          "de", tabla["F"]["N3"].notna().sum())
    print("Sujetos con IxF(N3) > IxF(Vigilia):", int((tabla["IxF"]["N3"] > tabla["IxF"]["Vigilia"]).sum()),
          "de", tabla["IxF"]["N3"].notna().sum())
    print("Sujetos con rho(REM) más empinado que rho(Vigilia):",
          int((tabla["rho"]["REM"] < tabla["rho"]["Vigilia"]).sum()), "de", tabla["rho"]["REM"].notna().sum())
    print("Sujetos con rho(REM) más empinado que rho(N3):",
          int((tabla["rho"]["REM"] < tabla["rho"]["N3"]).sum()), "de",
          (tabla["rho"]["REM"].notna() & tabla["rho"]["N3"].notna()).sum())


    print("Sujetos con rho2(REM) > rho2(N3):",
          int((tabla["rho2"]["REM"] > tabla["rho2"]["N3"]).sum()), "de",
          (tabla["rho2"]["REM"].notna() & tabla["rho2"]["N3"].notna()).sum())
    print("Sujetos con rho2(N3) mínimo entre las 5 etapas:",
          int((tabla["rho2"].idxmin(axis=1) == "N3").sum()), "de", len(tabla))


if __name__ == "__main__":
    main()
