"""
Simulación de potencia para la interacción K × F en X = K(rho) · F.

Pregunta: con cuántos sujetos y despertares por sujeto se detecta una
interacción multiplicativa entre K y F sobre la experiencia reportada X.

Supuestos (todos ajustables abajo):
- K y F estandarizados, correlacionados por compartir la misma señal (r_KF).
- Efectos principales de K y F sobre la experiencia latente.
- Interacción K×F de distinto tamaño (en desviaciones estándar de X latente).
- Variación entre sujetos: intercepto aleatorio y pendiente aleatoria de la interacción.
- X se reporta en escala 0-10 (ordinal, con redondeo y techo/suelo).
- Una fracción de despertares queda "sin recuerdo" y se excluye del análisis.
- Análisis: modelo dentro de sujeto (efectos fijos por sujeto) con errores
  robustos agrupados por sujeto; prueba bilateral de la interacción, alfa 0.05.
"""

import numpy as np
import pandas as pd

RNG = np.random.default_rng(20261206)

# ---- Parámetros ----
N_SUJETOS = [10, 20, 30, 40, 60, 80]
N_DESPERTARES = [10, 20, 40]
INTERACCION = [0.10, 0.20, 0.30]   # beta_KF, en DE de X latente
EFECTO_K = 0.40
EFECTO_F = 0.40
R_KF = 0.50                        # correlación entre K y F por compartir señal
DE_INTERCEPTO_SUJETO = 0.50
DE_PENDIENTE_INTERACCION = 0.10    # variación entre sujetos de la interacción
DE_RUIDO = 1.00
PROP_SIN_RECUERDO = 0.15
N_SIM = 500
ALFA = 0.05


def simular_dataset(n_suj, n_desp, beta_kf):
    suj = np.repeat(np.arange(n_suj), n_desp)
    n = n_suj * n_desp
    # K y F correlacionados
    z1 = RNG.standard_normal(n)
    z2 = RNG.standard_normal(n)
    K = z1
    F = R_KF * z1 + np.sqrt(1 - R_KF**2) * z2
    KF = K * F
    u0 = RNG.normal(0, DE_INTERCEPTO_SUJETO, n_suj)[suj]
    u1 = RNG.normal(0, DE_PENDIENTE_INTERACCION, n_suj)[suj]
    latente = (EFECTO_K * K + EFECTO_F * F + (beta_kf + u1) * KF
               + u0 + RNG.normal(0, DE_RUIDO, n))
    X = np.clip(np.round(5 + 2 * latente), 0, 10)
    recuerdo = RNG.random(n) > PROP_SIN_RECUERDO
    return suj[recuerdo], K[recuerdo], F[recuerdo], KF[recuerdo], X[recuerdo]


def prueba_interaccion(suj, K, F, KF, X):
    """Efectos fijos por sujeto (demeaning) + errores robustos agrupados."""
    df = pd.DataFrame({"s": suj, "K": K, "F": F, "KF": KF, "X": X})
    cols = ["K", "F", "KF", "X"]
    dm = df[cols] - df.groupby("s")[cols].transform("mean")
    Z = dm[["K", "F", "KF"]].to_numpy()
    y = dm["X"].to_numpy()
    ZtZ_inv = np.linalg.inv(Z.T @ Z)
    beta = ZtZ_inv @ Z.T @ y
    resid = y - Z @ beta
    # varianza robusta agrupada por sujeto
    meat = np.zeros((3, 3))
    for _, idx in df.groupby("s").indices.items():
        g = Z[idx].T @ resid[idx]
        meat += np.outer(g, g)
    G = df["s"].nunique()
    n, k = Z.shape
    ajuste = (G / (G - 1)) * ((n - 1) / (n - k))
    V = ajuste * ZtZ_inv @ meat @ ZtZ_inv
    t = beta[2] / np.sqrt(V[2, 2])
    # valor crítico t con G-1 grados de libertad (conservador)
    from scipy import stats
    p = 2 * stats.t.sf(abs(t), df=G - 1)
    return p < ALFA


def main():
    filas = []
    for beta_kf in INTERACCION:
        for n_suj in N_SUJETOS:
            for n_desp in N_DESPERTARES:
                exitos = sum(prueba_interaccion(*simular_dataset(n_suj, n_desp, beta_kf))
                             for _ in range(N_SIM))
                filas.append({"interaccion": beta_kf, "sujetos": n_suj,
                              "despertares": n_desp, "potencia": exitos / N_SIM})
    res = pd.DataFrame(filas)
    res.to_csv("resultados_potencia.csv", index=False)
    tabla = res.pivot_table(index=["interaccion", "sujetos"],
                            columns="despertares", values="potencia")
    print(tabla.round(2).to_string())


if __name__ == "__main__":
    main()
