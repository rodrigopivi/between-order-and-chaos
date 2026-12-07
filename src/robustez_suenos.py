"""Robustness checks on the DREAM results, added after an external review.

Exploratory: none of these checks was preregistered.

1. P1/P2 restricted to subjects with at least two awakenings of each type.
2. P3 (F vs rated intensity) computed within each subject, then tested across
   subjects, instead of pooling awakenings.
3. Integration (I) with experience vs without, two-sided.

Usage: python src/robustez_suenos.py   (reads results/suenos_resultados.csv)
"""
import os
import numpy as np
import pandas as pd
from scipy import stats

AQUI = os.path.dirname(os.path.abspath(__file__))
RES = os.environ.get("RESULTADOS", os.path.join(AQUI, "..", "results"))

d = pd.read_csv(os.path.join(RES, "suenos_resultados.csv"))
d = d[d.exp.isin([0, 2])]  # 0 = no experience, 2 = experience
cnt = d.groupby(["sujeto", "exp"]).size().unstack(fill_value=0)
m = d.groupby(["sujeto", "exp"])[["F", "rho", "I"]].mean().unstack()

filas = []


def prueba(col, sujetos, alt, etiqueta):
    x = m[col].loc[sujetos]
    dif = x[2] - x[0]
    p = stats.wilcoxon(dif, alternative=alt).pvalue
    filas.append({"prueba": etiqueta, "medida": col, "sujetos_mayor": int((dif > 0).sum()),
                  "sujetos": len(dif), "p": round(p, 4), "lado": alt})


todos = cnt.index[(cnt[0] >= 1) & (cnt[2] >= 1)]
dos = cnt.index[(cnt[0] >= 2) & (cnt[2] >= 2)]
for col in ["F", "rho"]:
    prueba(col, todos, "greater", "todos los sujetos")
    prueba(col, dos, "greater", "al menos 2 despertares de cada tipo")
prueba("I", todos, "two-sided", "todos los sujetos")

e = d[d.exp == 2].copy()
e["intensidad"] = e.percepcion + e.pensamiento
rs = []
for _, g in e.dropna(subset=["intensidad"]).groupby("sujeto"):
    if len(g) >= 3 and g.intensidad.nunique() > 1 and g.F.nunique() > 1:
        rs.append(stats.spearmanr(g.F, g.intensidad).statistic)
rs = np.array(rs)
t = stats.ttest_1samp(rs, 0)
filas.append({"prueba": "correlación F-intensidad dentro de sujeto (≥3 despertares)", "medida": "F",
              "sujetos_mayor": int((rs > 0).sum()), "sujetos": len(rs), "p": round(t.pvalue, 4),
              "lado": "two-sided", "r_media": round(rs.mean(), 3)})

out = pd.DataFrame(filas)
out.to_csv(os.path.join(RES, "robustez_suenos.csv"), index=False)
print(f"Sujetos con un solo despertar de algún tipo: {int(((cnt[0] == 1) | (cnt[2] == 1)).sum())}")
print(out.to_string(index=False))
