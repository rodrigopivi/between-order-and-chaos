"""Repite el banco de pruebas con la regla de actividad mínima, en 5 semillas,
y reporta media y desviación estándar de K en cada condición."""
import numpy as np
import pandas as pd
import pci_sintetico as P

condiciones = [("desconectada", None, None), ("uniforme", None, None)]
condiciones += [("mezcla", l, 1.2) for l in [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]]
condiciones += [("caos", 0.0, g) for g in [2.5, 5.0, 8.0, 12.0]]

filas = []
for semilla in range(5):
    P.rng = np.random.default_rng(100 + semilla)
    Wm, Wu = P.red("modular"), P.red("uniforme")
    for tipo, l, g in condiciones:
        if tipo in ("desconectada", "uniforme"):
            W, g_ = P.red(tipo), 1.2
            nombre = tipo
        elif tipo == "mezcla":
            W, g_ = (1 - l) * Wm + l * Wu, g
            nombre = f"mezcla uniforme {int(l*100)}%"
        else:
            W, g_ = Wm, g
            nombre = f"ganancia {g}"
        k, i, d, a = P.pci_sim(W, g_)
        filas.append({"semilla": semilla, "condicion": nombre, "K": k, "activas": a})

df = pd.DataFrame(filas)
df.to_csv("banco_semillas.csv", index=False)
orden = list(dict.fromkeys(df.condicion))
res = df.groupby("condicion").agg(K_media=("K", "mean"), K_de=("K", "std"),
                                  activas=("activas", "mean")).loc[orden]
res.to_csv("banco_estable.csv")
print(res.round(3).to_string())
