"""Valida rho = WPE × (1 - sincronía) con las señales sintéticas del banco."""
import numpy as np
import validacion_sintetica as V
from medidas_kf import rho

print("Barrido orden -> desorden (debe crecer)")
for r in np.round(np.linspace(0, 1, 6), 1):
    vals = []
    for _ in range(5):
        acople = 1 - r
        comun = V.familia(r)
        X = np.array([np.sqrt(acople) * comun + np.sqrt(1 - acople) * V.familia(r)
                      + 1e-3 * V.rng.standard_normal(len(V.t)) for _ in range(V.N_CANALES)])
        vals.append(rho(X, V.FS))
    m = np.mean(vals, axis=0)
    print(f"  barrido {r:.1f}: rho = {m[0]:.3f}   WPE = {m[1]:.3f}   sincronía = {m[2]:.3f}")

onda = np.sign(np.sin(2 * np.pi * 3 * V.t)) * 5
Xc = np.array([onda + 0.05 * V.rng.standard_normal(len(V.t)) for _ in range(V.N_CANALES)])
print("Crisis (debe ser bajo): rho = %.3f   WPE = %.3f   sincronía = %.3f" % rho(Xc, V.FS))

n = len(V.t)
base = V.ruido_rosa(n)
casos = {"idéntica (bajo)": np.array([base + 1e-3 * V.rng.standard_normal(n) for _ in range(8)]),
         "independiente blanca (alto)": V.rng.standard_normal((8, n))}
for k, X in casos.items():
    print(f"{k}: rho = %.3f   WPE = %.3f   sincronía = %.3f" % rho(X, V.FS))
