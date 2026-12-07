"""Synthetic benchmark: which measures of differentiation survive spectrum matching?

No real data. For simulated networks (disconnected, uniform, modular at several
gains), spontaneous activity is compared with multivariate phase-randomized
surrogates that keep every unit's power spectrum and all cross-spectra.

A useful measure must (1) differ between a signal and its surrogate, and
(2) do so most for modular networks in the middle range of gain, the
framework's "living zone". If a measure is the same in signal and surrogate,
the spectrum explains it.

Measures (each reported as real minus mean of 5 surrogates, "beyond"):
- F: Lempel-Ziv rate per unit, median-binarized (frozen tasa_F).
- LZ_st: spatiotemporal Lempel-Ziv of the whole binarized pattern sequence
  (all units at each time step, concatenated in time order), normalized by
  the shuffled sequence.
- states: number of distinct joint binary patterns (16 units) per 1000 steps.

Usage: python src/banco_mas_alla.py
"""
import os
import sys
import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from analizar_hmc import lz76_rapido as lz76  # noqa: E402  (numba)
from analizar_hmc import tasa_F        # noqa: E402
from sustitutos import sustituto       # noqa: E402

RES = os.environ.get("RESULTADOS", os.path.join(AQUI, "..", "results"))
N, T, RUIDO = 16, 3000, 0.05


def red(tipo, rng):
    if tipo == "desconectada":
        return np.eye(N) * 0.9
    if tipo == "uniforme":
        return np.full((N, N), 1.0 / N)
    W = np.zeros((N, N))
    for m in range(4):
        idx = slice(4 * m, 4 * m + 4)
        W[idx, idx] = rng.normal(0, 0.6, (4, 4))
    W += rng.normal(0, 0.15, (N, N)) * (rng.random((N, N)) < 0.3)
    return W / np.max(np.abs(np.linalg.eigvals(W)))


def simular(W, g, rng):
    x = rng.normal(0, 0.1, N)
    out = np.empty((N, T))
    for t in range(T + 200):
        x = np.tanh(g * W @ x) + RUIDO * rng.standard_normal(N)
        if t >= 200:
            out[:, t - 200] = x
    return out


def binarizar(X):
    return (X > np.median(X, axis=1, keepdims=True)).astype(np.uint8)


def lz_st(X, rng):
    B = binarizar(X).T.ravel()             # time-major: pattern by pattern
    c = lz76(B)
    c_sh = lz76(rng.permutation(B))
    return c / c_sh


def estados(X):
    B = binarizar(X)
    claves = (B * (1 << np.arange(N))[:, None]).sum(axis=0)
    return len(np.unique(claves)) / (X.shape[1] / 1000)


def medidas(X, rng):
    return {"F": tasa_F(X, 250.0), "LZ_st": lz_st(X, rng), "estados": estados(X)}


def main():
    condiciones = [("desconectada", 1.0), ("uniforme", 1.0)] + [("modular", g) for g in (0.5, 1.0, 1.5, 3.0, 6.0)]
    filas = []
    for semilla in range(5):
        for tipo, g in condiciones:
            rng = np.random.default_rng(1000 * semilla + int(10 * g))
            X = simular(red(tipo, rng), g, rng)
            real = medidas(X, rng)
            sus = [medidas(sustituto(X, s), rng) for s in range(5)]
            fila = {"semilla": semilla, "red": tipo, "ganancia": g}
            for k in real:
                fila[k] = real[k]
                fila[k + "_sust"] = np.mean([s[k] for s in sus])
                fila[k + "_mas_alla"] = real[k] - fila[k + "_sust"]
            filas.append(fila)
    df = pd.DataFrame(filas)
    df.to_csv(os.path.join(RES, "banco_mas_alla.csv"), index=False)
    cols = [c for c in df.columns if c.endswith("_mas_alla")]
    res = df.groupby(["red", "ganancia"])[cols + ["F", "LZ_st", "estados"]].agg(["mean", "std"]).round(3)
    print(res.to_string())


if __name__ == "__main__":
    main()
