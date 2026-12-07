"""
Ketamina subanestésica frente a vigilia (Farnes y colaboradores, Dryad).

K perturbacional sobre las respuestas a TMS (60 canales, -400 a 400 ms, pulso en t = 0):
  - promedio de ensayos; puntuación z por canal respecto a la línea base (-400 a -10 ms);
  - umbral: percentil 99 del máximo |z| entre canales en la línea base (control por familia);
  - matriz binaria de respuesta significativa entre 8 y 300 ms;
  - integración = fracción de canales con alguna respuesta;
  - diferenciación = LZ de la matriz / LZ de la matriz barajada (50 veces);
  - regla de actividad mínima: al menos 3% de celdas y 3 canales; si no, K = 0.
F, rho e I sobre el EEG espontáneo (épocas de 8 s, 62 canales), ojos abiertos y cerrados.
"""

import glob
import os
import re
import numpy as np
import pandas as pd
import scipy.io as sio
import mne
from scipy.stats import wilcoxon
from medidas_kf import integracion, rho
from analizar_hmc import lz76_rapido, tasa_F

BASE = os.environ.get("KETAMINA_DATOS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "ketamina", "Farnes_et_al_PLOS_ONE_Dryad"))
RESULTADOS = os.environ.get("RESULTADOS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results"))
rng = np.random.default_rng(2026)


def k_perturbacional(Y, t):
    prom = Y.mean(axis=2)
    lb = (t >= -400) & (t <= -10)
    post = (t >= 8) & (t <= 300)
    mu = prom[:, lb].mean(axis=1, keepdims=True)
    sd = prom[:, lb].std(axis=1, keepdims=True)
    z = (prom - mu) / sd
    umbral = np.percentile(np.abs(z[:, lb]).max(axis=0), 99)
    SS = (np.abs(z[:, post]) > umbral).astype(np.int8)
    integ = SS.any(axis=1).mean()
    if SS.mean() < 0.03 or SS.any(axis=1).sum() < 3:
        return 0.0, integ, 0.0, SS.mean()
    c = lz76_rapido(SS.T.flatten())
    c_azar = np.mean([lz76_rapido(rng.permutation(SS.flatten())) for _ in range(50)])
    difer = min(c / c_azar, 1.0)
    return integ * difer, integ, difer, SS.mean()


def evocadas():
    filas = []
    for f in sorted(glob.glob(f"{BASE}/evoked/*_EVKD_312Hz.mat")):
        suj, rec = os.path.basename(f).split("_")[:2]
        m = sio.loadmat(f)
        k, i, d, a = k_perturbacional(m["Y"], m["times"].ravel())
        filas.append({"sujeto": suj, "condicion": "Vigilia" if rec == "31" else "Ketamina",
                      "K": k, "integracion": i, "diferenciacion": d, "activas": a})
    return pd.DataFrame(filas)


def espontaneas():
    filas = []
    for suj in sorted({os.path.basename(p)[:3] for p in glob.glob(f"{BASE}/spontaneous/*.set")}):
        archivos = sorted(glob.glob(f"{BASE}/spontaneous/{suj}_*.set"),
                          key=lambda p: int(os.path.basename(p).split("_")[2][:4]))
        for n, p in enumerate(archivos):
            # Per the dataset readme: the first two recordings of each participant are wake, the last two ketamine.
            cond = "Vigilia" if n < 2 else "Ketamina"
            ojos = "cerrados" if re.search(r"clos|cloed", p, re.I) else "abiertos"
            try:
                ep = mne.read_epochs_eeglab(p, verbose=False)
                fs, datos = ep.info["sfreq"], ep.get_data()
            except Exception:
                # lectura directa del .fdt: float32, canales × muestras × épocas
                crudo = np.fromfile(p.replace(".set", ".fdt"), dtype="<f4")
                n_ch, n_pts, fs = 62, 2000, 250.0
                datos = crudo.reshape((n_ch, n_pts, -1), order="F").transpose(2, 0, 1)
                print(f"  lectura directa: {os.path.basename(p)} {datos.shape}")
            vals = []
            for X in datos:
                r, h, s = rho(X, fs)
                vals.append((tasa_F(X, fs), r, float(integracion(X))))
            F, R, I = np.mean(vals, axis=0)
            filas.append({"sujeto": suj, "condicion": cond, "ojos": ojos, "F": F, "rho": R, "I": I})
    return pd.DataFrame(filas)


def comparar(df, col, nombre):
    t = df.groupby(["sujeto", "condicion"])[col].mean().unstack()
    dif = t["Ketamina"] - t["Vigilia"]
    p = wilcoxon(dif).pvalue if (dif != 0).any() else 1.0
    print(f"{nombre}: vigilia {t['Vigilia'].mean():.3f}  ketamina {t['Ketamina'].mean():.3f}  "
          f"sube en {int((dif > 0).sum())} de {len(dif)}  Wilcoxon p = {p:.3f}")


if __name__ == "__main__":
    ev = evocadas()
    ev.to_csv(os.path.join(RESULTADOS, "ketamina_evocadas.csv"), index=False)
    print(ev.pivot(index="sujeto", columns="condicion", values="K").round(3))
    comparar(ev, "K", "K perturbacional")
    es = espontaneas()
    es.to_csv(os.path.join(RESULTADOS, "ketamina_espontaneas.csv"), index=False)
    for col in ["F", "rho", "I"]:
        comparar(es, col, f"{col} (ambos ojos)")
    for ojos in ["abiertos", "cerrados"]:
        sub = es[es.ojos == ojos]
        for col in ["F", "rho"]:
            comparar(sub, col, f"{col} (ojos {ojos})")
