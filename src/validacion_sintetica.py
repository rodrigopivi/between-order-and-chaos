"""
Validación de K y F con señales sintéticas cuyo comportamiento ya conocemos.

1. Barrido orden → desorden: cada canal mezcla una señal común estructurada
   (oscilación con ruido 1/f) con ruido blanco independiente. Peso del ruido = rho.
   Predicción: H y F suben con rho; I baja; K = C·I es baja en los extremos
   y máxima en la zona media.
2. Caso "crisis": oscilación de 3 Hz, idéntica y de gran amplitud en todos
   los canales. Predicción: E muy alta, pero F y K bajas.
"""

import numpy as np
from medidas_kf import medir

rng = np.random.default_rng(7)
FS = 250
SEG = 20
N_CANALES = 8
t = np.arange(FS * SEG) / FS


def ruido_rosa(n):
    f = np.fft.rfftfreq(n)
    espectro = rng.standard_normal(len(f)) + 1j * rng.standard_normal(len(f))
    espectro[1:] /= np.sqrt(f[1:])
    espectro[0] = 0
    x = np.fft.irfft(espectro, n)
    return x / x.std()


def familia(rho):
    """Una señal en el eje orden -> desorden.
    rho = 0: oscilación lenta y suave (casi todo patrones monótonos, orden).
    rho = 0.5: ruido 1/f (estructura compleja).
    rho = 1: ruido blanco (desorden)."""
    n = len(t)
    lento = np.sin(2 * np.pi * 1 * t + rng.uniform(0, 2 * np.pi))
    rosa = ruido_rosa(n)
    blanco = rng.standard_normal(n)
    if rho <= 0.5:
        a = 2 * rho
        x = (1 - a) * lento + a * rosa
    else:
        a = 2 * rho - 1
        x = (1 - a) * rosa + a * blanco
    return x / x.std()


def barrido(rhos):
    """Además, el acoplamiento entre canales baja con rho:
    en el orden total los canales son casi idénticos; en el desorden, independientes."""
    filas = []
    for rho in rhos:
        res = []
        acople = 1 - rho
        for _ in range(5):                      # 5 repeticiones por punto
            comun = familia(rho)
            X = np.array([np.sqrt(acople) * comun + np.sqrt(1 - acople) * familia(rho)
                          + 1e-3 * rng.standard_normal(len(t))
                          for _ in range(N_CANALES)])
            res.append(medir(X, FS))
        prom = {k: np.mean([r[k] for r in res]) for k in res[0]}
        prom["rho"] = rho
        filas.append(prom)
    return filas


def crisis():
    onda = np.sign(np.sin(2 * np.pi * 3 * t)) * 5     # punta-onda simplificada
    X = np.array([onda + 0.05 * rng.standard_normal(len(t)) for _ in range(N_CANALES)])
    return medir(X, FS)


def estructuras():
    """Tres organizaciones espaciales con la misma señal de base (ruido 1/f):
    identica: todos los canales iguales (redundancia total).
    independiente: ningún acoplamiento.
    modular: dos grupos muy acoplados por dentro y poco entre sí, más ruido propio."""
    n = len(t)
    casos = {}
    base = ruido_rosa(n)
    casos["identica"] = np.array([base + 1e-3 * rng.standard_normal(n) for _ in range(N_CANALES)])
    casos["independiente"] = np.array([ruido_rosa(n) for _ in range(N_CANALES)])
    g = ruido_rosa(n)
    m1, m2 = ruido_rosa(n), ruido_rosa(n)
    filas = []
    for c in range(N_CANALES):
        modulo = m1 if c < N_CANALES // 2 else m2
        filas.append(0.6 * modulo + 0.3 * g + 0.55 * ruido_rosa(n))
    casos["modular"] = np.array(filas)
    return {k: medir(v, FS) for k, v in casos.items()}


if __name__ == "__main__":
    import pandas as pd
    pd.set_option("display.width", 140)
    cols = ["rho", "H", "C", "I", "K", "CN", "F", "KxF", "CNxF", "E"]
    rhos = np.round(np.linspace(0, 1, 11), 1)
    df = pd.DataFrame(barrido(rhos))[cols]
    df.to_csv("validacion_barrido.csv", index=False)
    print("Barrido orden -> desorden")
    print(df.round(3).to_string(index=False))
    print("\nOrganización espacial (misma señal 1/f)")
    est = pd.DataFrame(estructuras()).T[cols[1:]]
    print(est.round(3).to_string())
    print("\nCaso crisis (hipersincronía)")
    print({k: round(v, 3) for k, v in crisis().items()})
