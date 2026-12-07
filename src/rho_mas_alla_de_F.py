"""
¿Predice rho la experiencia reportada más allá de lo que ya explica F?
Datos: DREAM (Tononi), despertares con experiencia (2) frente a sin experiencia (0).
Análisis exploratorio, no prerregistrado.

1. Residuo de rho: dentro de cada sujeto, se quita de rho la parte que predice F
   (regresión lineal centrada en el sujeto) y se compara el residuo entre condiciones.
2. Regresión logística con F y rho centradas en el sujeto, con errores agrupados
   por sujeto (GEE), para ver cuál aporta cuando están juntas.
"""

import os
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import wilcoxon

d = pd.read_csv(os.path.join(os.environ.get("RESULTADOS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")), "suenos_resultados.csv"))
d = d[d.exp.isin([0, 2])].copy()
d["y"] = (d.exp == 2).astype(int)
for c in ["F", "rho"]:
    d[c + "_c"] = d[c] - d.groupby("sujeto")[c].transform("mean")

r = np.corrcoef(d.F_c, d.rho_c)[0, 1]
print(f"Correlación dentro de sujeto entre F y rho: {r:.2f}  (n = {len(d)} despertares)")

b = np.polyfit(d.F_c, d.rho_c, 1)
d["rho_res"] = d.rho_c - np.polyval(b, d.F_c)
t = d.groupby(["sujeto", "y"]).rho_res.mean().unstack().dropna()
dif = t[1] - t[0]
print(f"Residuo de rho mayor con experiencia en {(dif > 0).sum()} de {len(dif)}, "
      f"Wilcoxon unilateral p = {wilcoxon(dif, alternative='greater').pvalue:.3f}")

z = d[["F_c", "rho_c"]] / d[["F_c", "rho_c"]].std()
X = sm.add_constant(z)
for nombre, cols in [("solo F", ["const", "F_c"]), ("solo rho", ["const", "rho_c"]),
                     ("F + rho", ["const", "F_c", "rho_c"])]:
    m = sm.GEE(d.y, X[cols], groups=d.sujeto, family=sm.families.Binomial()).fit()
    coefs = "  ".join(f"{c}: {m.params[c]:+.2f} (p = {m.pvalues[c]:.3f})" for c in cols[1:])
    print(f"{nombre:8s} {coefs}")
