"""
Prueba de F e I en EEG de sueño real (Sleep-EDF de PhysioNet).

Uso, en tu computadora:
    pip install mne numpy pandas scipy
    python analizar_sueno.py

Descarga automáticamente algunos sujetos de Sleep-EDF (requiere internet),
divide la noche en épocas de 30 s según el hipnograma y calcula F (bits/s)
e I sobre los dos canales de EEG (Fpz-Cz y Pz-Oz).

Predicción del marco (solo F e I; K necesita TMS-EEG):
    F: vigilia > REM > N1 > N2 > N3
    I·F: más alto en vigilia y REM que en N3

Limitación: con solo 2 canales, I es una medida muy pobre de integración.
"""

import numpy as np
import pandas as pd
import mne
from mne.datasets.sleep_physionet.age import fetch_data
from medidas_kf import tasa_diferenciacion, integracion

SUJETOS = [0, 1, 2, 3, 4]
EPOCA_S = 30
MAX_POR_ETAPA = 150
ETAPAS = {"Sleep stage W": "Vigilia", "Sleep stage 1": "N1", "Sleep stage 2": "N2",
          "Sleep stage 3": "N3", "Sleep stage 4": "N3", "Sleep stage R": "REM"}


def analizar_sujeto(psg, hyp):
    raw = mne.io.read_raw_edf(psg, preload=True, verbose=False)
    raw.pick(["EEG Fpz-Cz", "EEG Pz-Oz"])
    raw.filter(0.5, 40, verbose=False)
    raw.set_annotations(mne.read_annotations(hyp), emit_warning=False)
    fs = raw.info["sfreq"]
    datos = raw.get_data()
    # lista de épocas (inicio en s, etapa)
    epocas = []
    for ann in raw.annotations:
        etapa = ETAPAS.get(ann["description"])
        if etapa is None:
            continue
        for e in range(int(ann["duration"] // EPOCA_S)):
            epocas.append((ann["onset"] + e * EPOCA_S, etapa))
    # vigilia solo 30 min antes del primer sueño y 30 min después del último
    sueno = [t for t, et in epocas if et != "Vigilia"]
    ini, fin = min(sueno) - 1800, max(sueno) + 1800
    epocas = [(t, et) for t, et in epocas if ini <= t <= fin]
    # como máximo MAX_POR_ETAPA épocas por etapa, al azar con semilla fija
    rng = np.random.default_rng(2026)
    elegidas = []
    for et in set(e for _, e in epocas):
        de_etapa = [x for x in epocas if x[1] == et]
        k = min(MAX_POR_ETAPA, len(de_etapa))
        elegidas += [de_etapa[i] for i in rng.choice(len(de_etapa), k, replace=False)]
    filas = []
    for t, etapa in elegidas:
        a = int(t * fs)
        b = a + int(EPOCA_S * fs)
        if b > datos.shape[1]:
            continue
        X = datos[:, a:b]
        filas.append({"etapa": etapa,
                      "F": tasa_diferenciacion(X, fs),
                      "I": float(integracion(X))})
    return filas


def main():
    archivos = fetch_data(subjects=SUJETOS, recording=[1])
    todas = []
    for s, (psg, hyp) in zip(SUJETOS, archivos):
        filas = analizar_sujeto(psg, hyp)
        for f in filas:
            f["sujeto"] = s
        todas += filas
    df = pd.DataFrame(todas)
    df["IxF"] = df["I"] * df["F"]
    # equilibrar vigilia: el registro tiene horas de vigilia antes y después del sueño
    resumen = (df.groupby(["sujeto", "etapa"])[["F", "I", "IxF"]].mean()
                 .groupby("etapa").agg(["mean", "std"])
                 .reindex(["Vigilia", "REM", "N1", "N2", "N3"]))
    df.to_csv("sueno_epocas.csv", index=False)
    print(resumen.round(3).to_string())


if __name__ == "__main__":
    main()
