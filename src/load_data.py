"""Parse raw INSEE (base 2020) / IMF files into a clean 1978-2025 panel and encode
the external inputs of Rogé (2026): Cour des comptes emergency spending and Tableau 11."""
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore", message="Workbook contains no default style")
ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data/raw", ROOT / "data/processed"

# Cour des comptes emergency/stimulus spending, Md€ (Rogé 2026, Section IV.2 / Annexe 2).
# 2009-10: 27 Md€ (Assemblée nationale rapport 2813) split pro rata of 29 and 5.3.
EMERGENCY = {2009: 27 * 29 / 34.3, 2010: 27 * 5.3 / 34.3,
             2020: 66.8, 2021: 83.5, 2022: 54.3, 2023: 28.6, 2024: 9.7}

# Tableau 11 (net new compulsory-levy measures, points of GDP; + = tax increase).
# Rogé publishes ONLY sub-period totals; the annual DG Trésor series (DT 2025/2, tab. 6) could not be
# downloaded here, so each total is spread EVENLY over the years of its sub-period (assumption).
TABLEAU11 = [(1990, 1997, 2.4, "Approx. ΔTPO (Insee)"), (1998, 1999, 0.0, "AN rapport 247"),
             (2000, 2002, -2.5, "DGTPE 2009 / DG Trésor 2025"), (2003, 2006, 0.7, "DG Trésor 2025"),
             (2007, 2009, -1.9, "DG Trésor 2025"), (2010, 2014, 3.8, "DG Trésor 2025"),
             (2015, 2018, -0.1, "DG Trésor 2025"), (2019, 2023, -2.7, "DG Trésor 2025"),
             (2024, 2025, 1.0, "DG Trésor 2025 / RESF 2027")]


def _rows(path, sheet, header_row, key_col, label_col=None):
    """Read an INSEE sheet into {key: Series(year)}; header_row/key_col are 0-based."""
    raw = pd.read_excel(path, sheet_name=sheet, header=None)
    years = pd.to_numeric(raw.iloc[header_row, 2 if label_col is not None else 2:], errors="coerce")
    out = {}
    for _, r in raw.iloc[header_row + 1:].iterrows():
        k = r.iloc[key_col]
        if isinstance(k, str) and k.strip() and k not in out:
            out[k.strip()] = pd.Series(pd.to_numeric(r.iloc[2:].values, errors="coerce"),
                                       index=years.values[: len(r) - 2]).dropna()
    return out


def load_insee() -> pd.DataFrame:
    d = RAW / "insee"
    # GDP: nominal (1.101 level), real growth (1.102 %), deflator growth (1.103 %)
    gdp = _rows(d / "T_1101_1103_fr.xlsx", "T_1101 en niveau", 3, 0)["B1GQ"]
    g = _rows(d / "T_1101_1103_fr.xlsx", "T_1102 en évolution", 3, 0)["B1GQ"]
    p = _rows(d / "T_1101_1103_fr.xlsx", "T_1103 en évolution", 3, 0)["B1GQ"]
    # Maastricht debt, Md€ (rows 7-12 of T_3101, first occurrence of each code = level block)
    t31 = _rows(d / "t_3101_fr.xlsx", "T_3101", 3, 0)
    # T_3201: labels in column 1, years in header row 2 (col 1 onward)
    raw = pd.read_excel(d / "t_3201_fr.xlsx", sheet_name="t_3201", header=None)
    yrs = raw.iloc[2, 2:].astype(int).values
    lab = raw.iloc[:, 1].astype(str).str.strip()

    def row(label, nth=0):
        i = lab[lab == label].index[nth]
        return pd.Series(pd.to_numeric(raw.iloc[i, 2:].values, errors="coerce"), index=yrs)

    df = pd.DataFrame({
        "gdp_nominal": gdp, "gdp_real_growth_pct": g, "gdp_deflator_growth_pct": p,
        "debt_s13": t31["S13"], "debt_s1311": t31["S1311"], "debt_state_s13111": t31["S13111"],
        "debt_s13112": t31["S13112"], "debt_s1313": t31["S1313"], "debt_s1314": t31["S1314"],
        "expenditure_total": row("Total des dépenses"),
        "interest_paid_d41": row("Intérêts (D41)", 0),
        "revenue_total": row("Total des recettes"),
        "net_lending_b9nf": row("Capacité (+) ou besoin (-) de financement (B9NF)"),
    })
    df.index = df.index.astype(int)
    df = df.loc[1978:2025]
    df.index.name = "year"
    # derived (all € bn unless %)
    df["debt_ratio_s13"] = 100 * df.debt_s13 / df.gdp_nominal
    df["debt_ratio_state"] = 100 * df.debt_state_s13111 / df.gdp_nominal
    df["expenditure_ex_interest"] = df.expenditure_total - df.interest_paid_d41
    df["primary_balance"] = df.net_lending_b9nf + df.interest_paid_d41
    df["apparent_interest_rate_pct"] = 100 * df.interest_paid_d41 / df.debt_s13.shift(1)
    # stock-flow adjustment by difference: ΔD = -B9NF + SFA
    df["sfa"] = df.debt_s13.diff() + df.net_lending_b9nf
    assert abs(df.revenue_total - df.expenditure_total - df.net_lending_b9nf).max() < 0.1
    return df


def load_imf() -> pd.DataFrame:
    return pd.read_csv(RAW / "imf/weo_oct2026_ggxwdg_ngdp_2025.csv")


def emergency_series(years) -> pd.Series:
    return pd.Series({y: EMERGENCY.get(y, 0.0) for y in years}, name="emergency_spending_md")


def _tpo_shape() -> pd.Series:
    """1990-97 annual change in the compulsory-levy ratio (taxes + social contributions / GDP, T_3201):
    Rogé's own approximation for those years. Used only for the within-period shape; total rescaled to 2.4."""
    raw = pd.read_excel(RAW / "insee/t_3201_fr.xlsx", sheet_name="t_3201", header=None)
    lab = raw.iloc[:, 1].astype(str).str.strip()
    i = lab[lab == "Impôts et cotisations sociales"].index[0]
    tpo = pd.Series(pd.to_numeric(raw.iloc[i, 2:].values, errors="coerce"), index=raw.iloc[2, 2:].astype(int).values)
    r = 100 * tpo / load_insee().gdp_nominal
    return r.diff().loc[1990:1997]


def fiscal_measures() -> pd.DataFrame:
    rows = [(y, tot / (b - a + 1), src, tot) for a, b, tot, src in TABLEAU11 for y in range(a, b + 1)]
    m = pd.DataFrame(rows, columns=["year", "net_measure_pct_gdp", "source", "period_total"]).set_index("year")
    shape = _tpo_shape()
    m.loc[1990:1997, "net_measure_pct_gdp"] = shape / shape.sum() * 2.4
    m["annualisation"] = "even spread of Rogé Tableau 11 sub-period total (annual DG Trésor series unavailable); 1990-97: ΔTPO shape rescaled to 2.4"
    # self-check against Tableau 11 headline totals
    assert round(m.net_measure_pct_gdp.sum(), 1) == 0.7 and round(m.loc[2000:].net_measure_pct_gdp.sum(), 1) == -1.7
    return m


def build() -> pd.DataFrame:
    PROC.mkdir(parents=True, exist_ok=True)
    df = load_insee()
    df["emergency_spending_md"] = emergency_series(df.index)
    df.to_csv(PROC / "france_public_finances_1978_2025.csv")
    fiscal_measures().to_csv(PROC / "fiscal_measures_tableau11.csv")
    return df


if __name__ == "__main__":
    df = build()
    print(df.loc[[1980, 2007, 2012, 2019, 2025], ["debt_ratio_s13", "debt_ratio_state", "apparent_interest_rate_pct", "primary_balance"]].round(2))
