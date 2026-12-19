"""Replication of Rogé (2026): Annexe 1 decomposition, trend growth, Tableau 12/20 scenarios."""
import numpy as np
import pandas as pd
from pathlib import Path

from src import load_data as ld

OUT = ld.ROOT / "output/tables"
Y0, Y1 = 1980, 2025
CRISIS_EXCL = [1993, 2008, 2009, 2020, 2021]
CHECK = [2007, 2012, 2019, 2025]


# ---------------------------------------------------------------- Annexe 1 decomposition
def decompose(df: pd.DataFrame) -> pd.DataFrame:
    """Δd_t = d_{t-1}(r_t-g_t)/(1+g_t) - sprim_t + sfa_t  (all exact, SFA by difference)."""
    Y = df.gdp_nominal
    d = 100 * df.debt_s13 / Y
    g = df.gdp_real_growth_pct / 100
    infl = df.gdp_deflator_growth_pct / 100
    i = df.interest_paid_d41 / df.debt_s13.shift(1)
    r = (1 + i) / (1 + infl) - 1
    out = pd.DataFrame({"d": d, "g": g, "r": r, "infl": infl, "i": i})
    out["snowball"] = d.shift(1) * (r - g) / (1 + g)
    out["primary_deficit"] = -100 * df.primary_balance / Y
    out["sfa"] = d.diff() - out.snowball - out.primary_deficit
    out["delta_d"] = d.diff()
    return out.loc[1979:]


def episode(dec, a, b):
    s = dec.loc[a:b, ["delta_d", "primary_deficit", "snowball", "sfa"]].sum()
    return s


# ---------------------------------------------------------------- trend growth & crisis-free GDP
def trend_growth(df):
    y = np.arange(Y0, Y1 + 1)
    g = df.gdp_real_growth_pct.loc[Y0:Y1]
    m = ~g.index.isin(CRISIS_EXCL)
    slope, icpt = np.polyfit(y[m] - Y0, g.values[m], 1)
    return pd.Series(icpt + slope * (y - Y0), index=y) / 100, icpt, slope


class Model:
    def __init__(self, df: pd.DataFrame, measures: pd.Series | None = None):
        self.df = df
        yrs = np.arange(Y0, Y1 + 1)
        self.yrs = yrs
        self.gstar, self.icpt, self.slope = trend_growth(df)
        d = df.loc[Y0 - 1:Y1]
        self.Y = d.gdp_nominal.loc[Y0:Y1]
        self.D = d.debt_s13
        self.sfa = d.sfa.loc[Y0:Y1]
        self.infl = d.gdp_deflator_growth_pct.loc[Y0:Y1] / 100
        self.i = (d.interest_paid_d41 / d.debt_s13.shift(1)).loc[Y0:Y1]
        self.rev = d.revenue_total.loc[Y0:Y1]
        self.expx = d.expenditure_ex_interest.loc[Y0:Y1]
        self.emerg = ld.emergency_series(yrs)
        # real GDP level (index) and crisis-free level, calibrated to mean gap 0 over 1980-2007
        Q = (1 + d.gdp_real_growth_pct.loc[Y0:Y1] / 100).cumprod()
        Qs = (1 + self.gstar).cumprod()
        k = (Q / Qs).loc[Y0:2007].mean()  # mean(Q/(k Qs) - 1) = 0
        Qs = Qs * k
        self.gap = Q / Qs - 1
        self.Ys = self.Y * Qs / Q  # crisis-free nominal GDP, observed deflator
        self.Qs = Qs
        self.meas = measures if measures is not None else ld.fiscal_measures().net_measure_pct_gdp
        self.d_obs = 100 * self.D.loc[Y0:Y1] / self.Y

    def cum_measures(self, start=2000, only_cuts=False):
        m = self.meas.reindex(self.yrs).fillna(0.0).copy()
        m[m.index < start] = 0.0
        if only_cuts:
            m = m.clip(upper=0)
        return m.cumsum() / 100  # share of GDP

    def lagged_gap(self, lag=3):
        # Gap observed `lag` years earlier; pre-1980 gap unknown -> use the 1980 gap
        # (shortcut: choice reproduces Rogé's 2007 checkpoint; filling with 0 overshoots it by ~1.7 pts)
        return self.gap.shift(lag).bfill()

    def run(self, rate="obs", crisis=None, tax_start=None, only_cuts=False, support=True, **kw):
        """Simulate debt (% of simulated GDP). rate in {obs, trend, cap, real2}.
        crisis in {None, 'lag3', 'immediate', 'nominal', 'shares'}."""
        yrs = self.yrs
        i = self.i.copy()
        nom_trend = (1 + self.gstar) * (1 + self.infl) - 1  # nominal rate for real rate = g*
        if rate == "trend":
            i = nom_trend
        elif rate == "cap":
            i = np.minimum(i, nom_trend)
        elif rate == "real2":
            i = 1.02 * (1 + self.infl) - 1
        Y, rev, expx = self.Y.copy(), self.rev.copy(), self.expx.copy()
        if crisis:
            Ys = self.Ys
            rev = self.rev / self.Y * Ys
            emerg_removed = self.emerg if not kw.get("keep_support") else 0 * self.emerg
            share = self.expx / self.Y
            unemp = 0.05 * self.gap * Ys
            if crisis == "lag3":
                expx = share * self.Y / (1 + self.lagged_gap()) + unemp - emerg_removed
            elif crisis == "immediate":
                expx = share * Ys + unemp - emerg_removed
            elif crisis == "shares":  # unchanged GDP shares of spending and revenue (no unemployment, no support removal)
                expx = share * Ys - emerg_removed
            elif crisis == "nominal":  # spending at observed nominal level; balance semi-elasticity 0.6
                expx = self.expx - emerg_removed
                rev = self.rev - 0.6 * self.gap * Ys  # gap<0 -> revenue higher when gap closed
            Y = Ys
        if tax_start:
            rev = rev - self.cum_measures(tax_start, only_cuts) * Y
        # shortcut: simulation starts from the observed 1980 stock (first simulated year = 1981); reproduces Rogé's rate scenario
        D = {Y0: self.D.loc[Y0]}
        for t in yrs[1:]:
            D[t] = D[t - 1] * (1 + i[t]) - (rev[t] - expx[t]) + self.sfa[t]
        D = pd.Series(D)
        return 100 * D / Y.where(Y.index > Y0, self.Y)

    def expenditure_ratio(self):
        """Ex-interest spending: % observed GDP vs. (observed spending - emergency support) as % of crisis-free GDP."""
        return 100 * self.expx / self.Y, 100 * (self.expx - self.emerg) / self.Ys


# ---------------------------------------------------------------- tables
R12 = {  # Rogé Tableau 12 / 20 values at 2007, 2012, 2019, 2025
    "Dette observée": [65.5, 91.7, 98.2, 115.7],
    "Taux d'intérêt = croissance tendancielle": [47.0, 70.0, 79.4, 112.0],
    "Sans crise et sans mesures de soutien": [66.5, 76.4, 72.8, 73.8],
    "Sans mesures fiscales nouvelles depuis 2000": [48.7, 58.7, 64.3, 73.2],
    "Taux et crises réunis": [49.3, 57.3, 56.5, 67.5],
    "Les trois facteurs réunis": [32.6, 26.4, 24.5, 22.8],
}
R20 = {
    "Taux plafonné à la croissance tendancielle (2014)": [44.2, 66.9, 73.6, 93.6],
    "Taux réel égal à 2 %": [45.3, 68.5, 79.2, 114.1],
    "Sans crise, mesures de soutien maintenues": [66.5, 77.7, 74.1, 83.3],
    "Sans crise, parts de dépenses et recettes inchangées": [67.4, 87.0, 91.4, 97.5],
    "Sans crise, dépenses au niveau observé": [63.1, 74.0, 50.1, 22.0],
    "Sans mesures fiscales nouvelles depuis 1990": [81.0, 106.6, 128.2, 144.2],
    "Sans les seules baisses depuis 2000": [46.4, 49.1, 23.9, 9.5],
    "Trois facteurs, mesures depuis 1990": [63.8, 69.6, 84.5, 97.2],
}


def compare(name, series, ref, obs):
    row = {"scenario": name}
    for y, r in zip(CHECK, ref):
        row[f"ours_{y}"] = round(series[y], 1)
        row[f"roge_{y}"] = r
    row["ours_gap_2025"] = round(obs[2025] - series[2025], 1)
    row["roge_gap_2025"] = round(ref_gap(ref), 1)
    row["diff_2025"] = round(series[2025] - ref[3], 1)
    return row


def ref_gap(ref):
    return 115.7 - ref[3]


def scenarios(m: Model):
    S12 = {
        "Dette observée": m.run(),
        "Taux d'intérêt = croissance tendancielle": m.run(rate="trend"),
        "Sans crise et sans mesures de soutien": m.run(crisis="lag3"),
        "Sans mesures fiscales nouvelles depuis 2000": m.run(tax_start=2000),
        "Taux et crises réunis": m.run(rate="trend", crisis="lag3"),
        "Les trois facteurs réunis": m.run(rate="trend", crisis="lag3", tax_start=2000),
    }
    S20 = {
        "Taux plafonné à la croissance tendancielle (2014)": m.run(rate="cap"),
        "Taux réel égal à 2 %": m.run(rate="real2"),
        "Sans crise, mesures de soutien maintenues": m.run(crisis="lag3", keep_support=True),
        "Sans crise, parts de dépenses et recettes inchangées": m.run(crisis="shares"),
        "Sans crise, dépenses au niveau observé": m.run(crisis="nominal"),
        "Sans mesures fiscales nouvelles depuis 1990": m.run(tax_start=1990),
        "Sans les seules baisses depuis 2000": m.run(tax_start=2000, only_cuts=True),
        "Trois facteurs, mesures depuis 1990": m.run(rate="trend", crisis="lag3", tax_start=1990),
    }
    return S12, S20


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    df = ld.build()
    m = Model(df)
    obs = m.d_obs
    pd.set_option("display.width", 250)

    # trend growth
    print(f"Trend growth: {100*m.gstar[1980]:.2f}% (1980) -> {100*m.gstar[2025]:.2f}% (2025); slope {m.slope:.4f} pt/yr [Rogé 2.50 / 1.55 / -0.021]")
    print(f"GDP below crisis-free path: 2012 {-100*m.gap[2012]:.1f}%  2019 {-100*m.gap[2019]:.1f}%  2025 {-100*m.gap[2025]:.1f}% [Rogé 4.5/7/10.7]")

    S12, S20 = scenarios(m)
    rows = [compare(k, v, R12[k], obs) for k, v in S12.items()]
    rep = pd.DataFrame(rows)
    rep.to_csv(OUT / "replication_comparison.csv", index=False)
    rows = [compare(k, v, R20[k], obs) for k, v in S20.items()]
    sens = pd.DataFrame(rows)
    sens.to_csv(OUT / "sensitivity_tableau20.csv", index=False)
    print("\nTableau 12"); print(rep.to_string(index=False))
    print("\nTableau 20"); print(sens.to_string(index=False))

    # Tableau 5 / 9
    dec = decompose(df)
    t5 = pd.DataFrame({f"{a}-{b}": episode(dec, a + 1, b) for a, b in [(1980, 2012), (2012, 2025), (1980, 2025)]}).T
    t5_ref = pd.DataFrame({"delta_d": [70.4, 23.9, 94.4], "primary_deficit": [24.2, 37.4, 61.7], "snowball": [24.3, -13.4, 10.9], "sfa": [21.9, -0.1, 21.8]}, index=t5.index)
    t5.round(1).to_csv(OUT / "decomposition_tableau5.csv")
    print("\nTableau 5 (ours | Rogé)"); print(pd.concat([t5.round(1), t5_ref], axis=1, keys=["ours", "roge"]).to_string())
    eps = {"2008-2013 crise financière": (2008, 2013, [29.1, 17.8, 8.1, 3.2]), "2020 crise sanitaire": (2020, 2020, [16.7, 7.7, 6.1, 3.0]),
           "2021-2023 rebond et inflation": (2021, 2023, [-5.4, 11.5, -16.8, -0.1]), "2024-2025": (2024, 2025, [6.2, 6.6, -1.6, 1.2])}
    t9 = []
    for k, (a, b, ref) in eps.items():
        s = episode(dec, a, b)
        t9.append({"episode": k, **{c: round(s[c], 1) for c in s.index}, **{f"roge_{c}": r for c, r in zip(s.index, ref)}})
    t9 = pd.DataFrame(t9); t9.to_csv(OUT / "crisis_episodes_tableau9.csv", index=False)
    print("\nTableau 9"); print(t9.to_string(index=False))
    print("\n2025 stabilising primary balance check: snowball 2025 =", round(dec.snowball[2025], 2), "| r 2025 =", round(100 * dec.r[2025], 2), "g =", round(100 * dec.g[2025], 2), "| sprim =", round(-dec.primary_deficit[2025], 2))

    # expenditure ex-interest
    e_obs, e_sim = m.expenditure_ratio()
    print(f"\nExpenditure ex-interest %GDP obs 2000 {e_obs[2000]:.1f} -> 2025 {e_obs[2025]:.1f} [49.7 -> 55.1]; crisis-free (obs. spending ex-support / trend GDP) 2000 {e_sim[2000]:.1f} -> 2025 {e_sim[2025]:.1f} [50.9 -> 49.2]")
    pd.DataFrame({"obs_pct_gdp": e_obs, "crisisfree_pct_trend_gdp": e_sim}).to_csv(OUT / "expenditure_ex_interest.csv")
    allscen = pd.DataFrame({**S12, **S20}); allscen.index.name = "year"; allscen.to_csv(OUT / "scenario_paths.csv")
    return m, S12, S20, e_obs, e_sim


if __name__ == "__main__":
    main()
