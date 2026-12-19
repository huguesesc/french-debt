"""Five publication-quality figures (300 dpi) in output/figures/."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src import load_data as ld
from src.replicate_audit import R20, Model

FIG = ld.ROOT / "output/figures"
C = {"obs": "#1f3a5f", "state": "#c8553d", "cf": "#2a9d8f", "grey": "#6b7280", "gold": "#e9a23b", "purple": "#7b5ea7"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "axes.titleweight": "bold", "axes.titlesize": 13, "figure.dpi": 100})
SRC_INSEE = "Source : Insee, comptes nationaux annuels base 2020 (tableaux 1.101, 3.101, 3.201)"


def _save(fig, name, src, y=0.005):
    fig.text(0.01, y, src, fontsize=8, color=C["grey"], ha="left", va="bottom")
    fig.savefig(FIG / name, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig1(df):
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.plot(df.index, df.debt_ratio_s13, color=C["obs"], lw=2.6, label="Dette publique (S13)")
    ax.plot(df.index, df.debt_ratio_state, color=C["state"], lw=2.2, label="Dette de l'État (S13111)")
    ax.axhline(60, color=C["grey"], ls="--", lw=1)
    ax.text(1978.5, 62, "Critère de Maastricht : 60 %", color=C["grey"], fontsize=9)
    for y, lab in [(2008, "Crise financière 2008"), (2020, "Covid 2020")]:
        ax.axvline(y, color=C["gold"], lw=1.2, ls=":")
        ax.text(y - .4, 2, lab, rotation=90, va="bottom", ha="right", fontsize=9, color="#8a5a00")
    for y, off in [(1980, (3, 14)), (2025, (-4, 9))]:
        v = df.debt_ratio_s13[y]
        ax.annotate(f"{y} : {v:.1f} %", (y, v), xytext=(y + off[0], v + off[1]), fontsize=11, fontweight="bold", color=C["obs"],
                    arrowprops=dict(arrowstyle="-", color=C["obs"]), ha="center")
    ax.set(xlim=(1978, 2026), ylim=(0, 135), ylabel="% du PIB", title="Dette publique de la France, 1978-2025")
    ax.legend(loc="upper left", frameon=False, bbox_to_anchor=(0.02, 0.9))
    _save(fig, "fig1_dette_publique_etat_1978_2025.png", SRC_INSEE + ". Réplication de la figure 2 du rapport Rogé (2026).")


def fig2(df, e_sim):
    fig, ax = plt.subplots(figsize=(10, 5.6))
    y = df.loc[1980:2025]
    ax.plot(y.index, 100 * y.expenditure_ex_interest / y.gdp_nominal, color=C["obs"], lw=2.4, label="Dépenses hors intérêts (% du PIB observé)")
    ax.plot(y.index, 100 * y.revenue_total / y.gdp_nominal, color=C["state"], lw=2.4, label="Recettes (% du PIB observé)")
    ax.plot(e_sim.index, e_sim.values, color=C["cf"], lw=2.4, ls="--", label="Dépenses hors intérêts et hors soutien\n(% du PIB tendanciel sans crise)")
    for yr, v in [(2000, y.expenditure_ex_interest[2000] / y.gdp_nominal[2000] * 100), (2025, y.expenditure_ex_interest[2025] / y.gdp_nominal[2025] * 100)]:
        ax.annotate(f"{v:.1f}", (yr, v), xytext=(0, -16) if yr == 2000 else (0, 8), textcoords="offset points", ha="center", fontsize=9, color=C["obs"], fontweight="bold")
    for yr in (2000, 2025):
        ax.annotate(f"{e_sim[yr]:.1f}", (yr, e_sim[yr]), xytext=(0, 8) if yr == 2000 else (0, -14), textcoords="offset points", ha="center", fontsize=9, color=C["cf"], fontweight="bold")
    ax.set(xlim=(1980, 2025.5), ylim=(36, 62), ylabel="%", title="Dépenses et recettes publiques, 1980-2025")
    ax.legend(loc="lower right", frameon=False, fontsize=9)
    _save(fig, "fig2_depenses_recettes_1978_2025.png", SRC_INSEE + " ; calculs d'après Rogé (2026), annexe 2 (trajectoire sans crise reconstruite ici).")


def fig3(S12):
    fig, ax = plt.subplots(figsize=(10, 5.8))
    spec = [("Dette observée", C["obs"], "Dette observée", 3), ("Taux d'intérêt = croissance tendancielle", C["gold"], "Taux d'intérêt = croissance tendancielle", 2),
            ("Sans crise et sans mesures de soutien", C["cf"], "Sans crises ni mesures de soutien", 2),
            ("Sans mesures fiscales nouvelles depuis 2000", C["state"], "Sans mesures fiscales nouvelles depuis 2000", 2),
            ("Les trois facteurs réunis", C["purple"], "Les trois facteurs réunis", 2.4)]
    for k, c, lab, lw in spec:
        s = S12[k]
        ax.plot(s.index, s.values, color=c, lw=lw, label=f"{lab} ({s[2025]:.0f} %)")
    ax.set(xlim=(1980, 2025), ylim=(0, 125), ylabel="% du PIB", title="Dette publique : trajectoires contrefactuelles (réplication du tableau 12)")
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    _save(fig, "fig3_scenarios_contrefactuels_1980_2025.png", SRC_INSEE + " ; DG Trésor (tableau 11, annualisation approchée) ; Cour des comptes. Calculs de l'auteur selon Rogé (2026).")


def fig4(m, S20, S12):
    obs25 = m.d_obs[2025]
    items = [("Taux plafonné à la croissance (2014)", S20["Taux plafonné à la croissance tendancielle (2014)"], R20["Taux plafonné à la croissance tendancielle (2014)"], "rate"),
             ("Taux réel constant de 2 %", S20["Taux réel égal à 2 %"], R20["Taux réel égal à 2 %"], "rate"),
             ("Taux = croissance tendancielle (retenu)", S12["Taux d'intérêt = croissance tendancielle"], [0, 0, 0, 112.0], "rate"),
             ("Sans crise, dépenses : parts du PIB inchangées", S20["Sans crise, parts de dépenses et recettes inchangées"], R20["Sans crise, parts de dépenses et recettes inchangées"], "crisis"),
             ("Sans crise, soutien maintenu", S20["Sans crise, mesures de soutien maintenues"], R20["Sans crise, mesures de soutien maintenues"], "crisis"),
             ("Sans crise, ajustement à 3 ans (retenu)", S12["Sans crise et sans mesures de soutien"], [0, 0, 0, 73.8], "crisis"),
             ("Sans crise, dépenses au niveau observé", S20["Sans crise, dépenses au niveau observé"], R20["Sans crise, dépenses au niveau observé"], "crisis"),
             ("Mesures fiscales depuis 2000 (retenu)", S12["Sans mesures fiscales nouvelles depuis 2000"], [0, 0, 0, 73.2], "tax"),
             ("Mesures fiscales depuis 1990", S20["Sans mesures fiscales nouvelles depuis 1990"], R20["Sans mesures fiscales nouvelles depuis 1990"], "tax"),
             ("Seules les baisses depuis 2000 annulées", S20["Sans les seules baisses depuis 2000"], R20["Sans les seules baisses depuis 2000"], "tax")]
    col = {"rate": C["gold"], "crisis": C["cf"], "tax": C["state"]}
    fig, ax = plt.subplots(figsize=(11, 6.2))
    ypos = np.arange(len(items))[::-1]
    for yp, (lab, s, ref, k) in zip(ypos, items):
        eff = s[2025] - obs25
        ax.barh(yp, eff, color=col[k], height=.62)
        ax.plot(ref[3] - 115.7, yp, marker="D", color="black", ms=6, ls="", zorder=5)
        ax.text(62, yp, f"{eff:+.1f}  ({ref[3] - 115.7:+.1f})", va="center", ha="right", fontsize=9.5, fontweight="bold")
    ax.axvline(0, color="black", lw=1)
    ax.set_yticks(ypos, [i[0] for i in items])
    ax.set(xlim=(-125, 64), xlabel="Effet sur la dette publique de 2025 (points de PIB ; négatif = dette plus faible)",
           title="Sensibilité méthodologique (tableau 20) : l'effet dépend des hypothèses")
    ax.grid(axis="y", visible=False)
    ax.plot([], [], "D", color="black", label="Valeur publiée par Rogé (2026)")
    ax.text(62, len(items) - .55, "réplication (Rogé)", ha="right", va="center", fontsize=8.5, color=C["grey"])
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    ax.text(0.01, 0.665, "Départ des mesures fiscales : 2000 → −42 pts ; 1990 → +28/+32 pts\nRègle de dépenses en crise : de −18 à −94 pts",
            transform=ax.transAxes, ha="left", va="top", fontsize=9, color=C["grey"])
    _save(fig, "fig4_sensibilite_methodologique.png", SRC_INSEE + " ; Rogé (2026), annexe 2, tableau 20 (losanges) ; réplication de l'auteur (barres).")


def fig5(imf, S12):
    fr = {"Belgium": "Belgique", "Brazil": "Brésil", "Canada": "Canada", "China": "Chine", "Germany": "Allemagne", "Spain": "Espagne",
          "France": "France", "United Kingdom": "Royaume-Uni", "India": "Inde", "Italy": "Italie", "Japan": "Japon", "United States": "États-Unis"}
    d = imf.set_index("country").ggxwdg_ngdp_pct.rename(index=fr).sort_values()
    labels = list(d.index) + ["France sans crise\n(réplic.)", "France sans mesures\nfiscales (réplic.)"]
    vals = list(d.values) + [S12["Sans crise et sans mesures de soutien"][2025], S12["Sans mesures fiscales nouvelles depuis 2000"][2025]]
    order = np.argsort(vals)
    fig, ax = plt.subplots(figsize=(11, 6))
    for pos, i in enumerate(order):
        lab, v = labels[i], vals[i]
        cf = "réplic" in lab
        fr = lab == "France"
        ax.bar(pos, v, color=C["state"] if fr else (C["cf"] if cf else "#9aa5b1"), hatch="//" if cf else None, edgecolor="white" if not cf else C["cf"], width=.72)
        ax.text(pos, v + 2, f"{v:.0f}", ha="center", fontsize=9.5, fontweight="bold")
    ax.set_xticks(range(len(order)), [labels[i] for i in order], rotation=35, ha="right", fontsize=9.5)
    ax.axhline(60, color=C["grey"], ls="--", lw=1)
    ax.set(ylabel="% du PIB", ylim=(0, 220), title="Dette publique brute 2025 : comparaison internationale")
    ax.grid(axis="x", visible=False)
    _save(fig, "fig5_comparaison_internationale_2025.png", "Source : FMI, World Economic Outlook (octobre 2026), dette brute des administrations publiques, 2025 ; France contrefactuelle : calculs de l'auteur (Insee base 2020).", y=-0.16)


def main(m=None, S12=None, S20=None, e_sim=None):
    from src.replicate_audit import main as run
    FIG.mkdir(parents=True, exist_ok=True)
    if m is None:
        m, S12, S20, _, e_sim = run()
    df = ld.load_insee()
    fig1(df); fig2(df, e_sim); fig3(S12); fig4(m, S20, S12); fig5(ld.load_imf(), S12)
    print("figures written to", FIG)


if __name__ == "__main__":
    main()
