"""Figures for the README and brochures, in English and Spanish.

Usage: python src/figuras.py   (reads results/, writes figuras/)
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
RES = os.environ.get("RESULTADOS", os.path.join(AQUI, "..", "results"))
OUT = os.path.join(AQUI, "..", "figuras")
os.makedirs(OUT, exist_ok=True)

BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#9c9c9c"
INK, INK2 = "#191919", "#666666"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#cccccc",
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": "#eeeeee", "grid.linewidth": 0.8,
    "axes.axisbelow": True, "axes.titlesize": 11, "axes.titlecolor": INK,
    "axes.titleweight": "bold", "axes.titlelocation": "left",
})

T = {
    "en": dict(
        stages=["Wake", "N1", "REM", "N2", "N3"],
        f_title="F: new states per second", f_unit="bits/s",
        r_title="ρ: from order (0) to disorder (1)",
        sleep_note="HMC sleep data, 25 new subjects. Thin lines: each person. Dot: average.",
        wake="Wake", ket="Ketamine",
        k_title="K (pulse response)", ket_note="TMS-EEG, 10 people. Each line is one person.",
        exp_labels=["No\nexperience", "Experience,\nno recall", "Experience"],
        exp_note="N2 sleep, 39 people, 287 awakenings. Last 20 s before each awakening. Dot: mean across people; line: 95% interval.",
        bench_title="K in simulated networks", bench_note="Synthetic benchmark, 5 random seeds per network. Bars: mean ± SD.",
        bench=["Disconnected", "All identical", "Modular", "Partly mixed", "Fully mixed"],
        bench_y="K",
    ),
    "es": dict(
        stages=["Vigilia", "N1", "REM", "N2", "N3"],
        f_title="F: estados nuevos por segundo", f_unit="bits/s",
        r_title="ρ: del orden (0) al desorden (1)",
        sleep_note="Datos de sueño HMC, 25 sujetos nuevos. Líneas finas: cada persona. Punto: promedio.",
        wake="Vigilia", ket="Ketamina",
        k_title="K (resp. a un pulso)", ket_note="TMS-EEG, 10 personas. Cada línea es una persona.",
        exp_labels=["Sin\nexperiencia", "Experiencia\nsin recuerdo", "Con\nexperiencia"],
        exp_note="Sueño N2, 39 personas, 287 despertares. Últimos 20 s antes de despertar. Punto: media entre personas; línea: intervalo del 95%.",
        bench_title="K en redes simuladas", bench_note="Banco sintético, 5 semillas por red. Barras: media ± DE.",
        bench=["Desconectada", "Todo idéntico", "Modular", "Mezcla parcial", "Mezcla total"],
        bench_y="K",
    ),
}
ORDER = ["Vigilia", "N1", "REM", "N2", "N3"]


def guardar(fig, nombre):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(OUT, f"{nombre}.{ext}"), dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def sueno(t, lang):
    h = pd.read_csv(os.path.join(RES, "hmc_confirmacion.csv"))
    m = h.groupby(["sujeto", "etapa"])[["F", "rho2"]].mean().unstack().dropna()
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
    for ax, col, title, ylab in [(axes[0], "F", t["f_title"], t["f_unit"]), (axes[1], "rho2", t["r_title"], "ρ")]:
        v = m[col][ORDER].values
        x = np.arange(5)
        for row in v:
            ax.plot(x, row, color=BLUE, alpha=0.15, lw=1)
        ax.plot(x, v.mean(0), color=BLUE, lw=2, marker="o", ms=8, markeredgecolor="white", markeredgewidth=2)
        ax.set_xticks(x, t["stages"]); ax.set_title(title); ax.set_ylabel(ylab)
    fig.text(0.0, -0.04, t["sleep_note"], color=INK2, fontsize=8.5)
    guardar(fig, f"sueno_{lang}")


def ketamina(t, lang):
    ev = pd.read_csv(os.path.join(RES, "ketamina_evocadas.csv")).groupby(["sujeto", "condicion"]).K.mean().unstack()
    es = pd.read_csv(os.path.join(RES, "ketamina_espontaneas.csv")).groupby(["sujeto", "condicion"])[["F", "rho"]].mean().unstack()
    paneles = [(ev, t["k_title"]), (es["F"], t["f_title"].split(":")[0] + " (bits/s)"), (es["rho"], "ρ")]
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.4))
    fig.subplots_adjust(wspace=0.4)
    for ax, (d, title) in zip(axes, paneles):
        d = d.dropna()
        for _, r in d.iterrows():
            up = r["Ketamina"] > r["Vigilia"]
            ax.plot([0, 1], [r["Vigilia"], r["Ketamina"]], color=ORANGE if up else GRAY, lw=1.4, marker="o", ms=5, alpha=0.8)
        ax.set_xticks([0, 1], [t["wake"], t["ket"]]); ax.set_xlim(-0.3, 1.3)
        n_up = int((d["Ketamina"] > d["Vigilia"]).sum())
        ax.set_title(f"{title}   ↑ {n_up}/{len(d)}")
    fig.text(0.0, -0.04, t["ket_note"], color=INK2, fontsize=8.5)
    guardar(fig, f"ketamina_{lang}")


def experiencia(t, lang):
    d = pd.read_csv(os.path.join(RES, "suenos_resultados.csv"))
    s = d.groupby(["sujeto", "exp"])[["F", "rho"]].mean().reset_index()
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
    for ax, col, title in [(axes[0], "F", t["f_title"] + " (bits/s)"), (axes[1], "rho", "ρ")]:
        medias, ics = [], []
        for e in (0, 1, 2):
            v = s[s.exp == e][col]
            medias.append(v.mean()); ics.append(1.96 * v.std() / np.sqrt(len(v)))
        for i, (m, ic) in enumerate(zip(medias, ics)):
            c = BLUE if i == 2 else GRAY
            ax.plot([i, i], [m - ic, m + ic], color=c, lw=2)
            ax.plot(i, m, "o", color=c, ms=10, markeredgecolor="white", markeredgewidth=2)
        ax.set_xlim(-0.5, 2.5)
        ax.set_xticks(range(3), t["exp_labels"]); ax.set_title(title)
    fig.text(0.0, -0.06, t["exp_note"], color=INK2, fontsize=8.5)
    guardar(fig, f"experiencia_{lang}")


def banco(t, lang):
    b = pd.read_csv(os.path.join(RES, "banco_estable.csv")).set_index("condicion")
    filas = ["desconectada", "uniforme", "mezcla uniforme 0%", "mezcla uniforme 50%", "mezcla uniforme 100%"]
    v = b.loc[filas]
    fig, ax = plt.subplots(figsize=(7, 3.4))
    colores = [GRAY, GRAY, BLUE, BLUE, GRAY]
    ax.bar(range(5), v.K_media, yerr=v.K_de, color=colores, width=0.55, capsize=4, error_kw=dict(ecolor=INK2, lw=1))
    ax.set_xticks(range(5), t["bench"]); ax.set_ylabel(t["bench_y"]); ax.set_title(t["bench_title"]); ax.set_ylim(0, 1)
    fig.text(0.0, -0.04, t["bench_note"], color=INK2, fontsize=8.5)
    guardar(fig, f"banco_k_{lang}")


if __name__ == "__main__":
    for lang, t in T.items():
        sueno(t, lang); ketamina(t, lang); experiencia(t, lang); banco(t, lang)
    print("ok:", sorted(os.listdir(OUT)))
