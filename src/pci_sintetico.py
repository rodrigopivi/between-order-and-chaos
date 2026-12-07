"""
Banco de pruebas para una K perturbacional (tipo PCI) en redes simuladas.

Red: x(t+1) = tanh(g · W x(t)) + ruido, con 16 unidades.
Perturbación: un empujón en la unidad 0 en t = 0.
PCI_sim: complejidad de Lempel-Ziv de la matriz binaria de respuesta
significativa (unidades × tiempo), normalizada por su entropía de fuente,
como en el PCI de Casali y colaboradores (versión simplificada).

Predicción del marco: PCI bajo en red desconectada (respuesta local),
bajo en red uniforme (respuesta global pero idéntica en todas partes),
alto en red modular; y en la red modular, bajo con ganancia baja (orden),
alto en la zona media y bajo en el caos (la respuesta deja de ser reproducible).
"""

import numpy as np
from medidas_kf import lz76

rng = np.random.default_rng(11)
N = 16
T_PRE, T_POST = 50, 80
ENSAYOS = 200
RUIDO = 0.05
EMPUJON = 1.5
ACT_MIN_CELDAS = 40        # 40 de 16 × 80 = 1280 celdas, alrededor del 3%
ACT_MIN_UNIDADES = 3


def red(tipo):
    if tipo == "desconectada":
        W = np.eye(N) * 0.9
    elif tipo == "uniforme":
        W = np.full((N, N), 1.0 / N)       # todos iguales: radio espectral = 1
    elif tipo == "modular":
        W = np.zeros((N, N))
        for m in range(4):                         # 4 módulos de 4 unidades
            idx = slice(4 * m, 4 * m + 4)
            W[idx, idx] = rng.normal(0, 0.6, (4, 4))
        W += rng.normal(0, 0.15, (N, N)) * (rng.random((N, N)) < 0.3)
        W /= np.max(np.abs(np.linalg.eigvals(W)))  # radio espectral = 1
    return W


def simular(W, g, perturbar):
    x = rng.normal(0, 0.1, N)
    for _ in range(T_PRE):
        x = np.tanh(g * W @ x) + RUIDO * rng.standard_normal(N)
    if perturbar:
        x[:4] += EMPUJON                    # se perturba el primer módulo
    out = np.empty((N, T_POST))
    for t in range(T_POST):
        x = np.tanh(g * W @ x) + RUIDO * rng.standard_normal(N)
        out[:, t] = x
    return out


def pci_sim(W, g):
    """Devuelve (K_pert, integración, diferenciación, fracción activa).
    integración: fracción de unidades con alguna respuesta significativa.
    diferenciación: LZ de la matriz de respuesta / LZ de la misma matriz barajada
    (misma cantidad de actividad, sin estructura). 1 = tan variada como el azar;
    cerca de 0 = respuesta estereotipada o repetitiva.
    K_pert = integración × diferenciación."""
    base = np.array([simular(W, g, False) for _ in range(ENSAYOS)])
    pert = np.array([simular(W, g, True) for _ in range(ENSAYOS)])
    evocada = pert.mean(0) - base.mean(0)
    ee = np.sqrt(pert.var(0) / ENSAYOS + base.var(0) / ENSAYOS)
    SS = (np.abs(evocada) > 3 * ee).astype(int)
    p = SS.mean()
    integ = SS.any(axis=1).mean()
    # Regla de actividad mínima (fijada antes de mirar resultados):
    # al menos ACT_MIN_CELDAS celdas significativas y ACT_MIN_UNIDADES unidades.
    # Por debajo, no hay respuesta integrada y K = 0.
    if SS.sum() < ACT_MIN_CELDAS or SS.any(axis=1).sum() < ACT_MIN_UNIDADES:
        return 0.0, integ, 0.0, p
    c = lz76(SS.T.flatten())
    c_azar = np.mean([lz76(rng.permutation(SS.flatten())) for _ in range(50)])
    difer = min(c / c_azar, 1.0)
    return integ * difer, integ, difer, p


if __name__ == "__main__":
    fila = "  {:14s} K = {:.3f}   integración = {:.2f}   diferenciación = {:.2f}   activas = {:.2f}"
    print("Estructuras (ganancia g = 1.2)")
    for tipo in ["desconectada", "uniforme", "modular"]:
        print(fila.format(tipo, *pci_sim(red(tipo), 1.2)))

    print("\nBarrido de ganancia en red modular (orden -> caos)")
    W = red("modular")
    for g in [0.3, 0.6, 0.9, 1.1, 1.3, 1.6, 2.0, 2.5, 3.5, 5.0]:
        print(fila.format(f"g = {g}", *pci_sim(W, g)))
