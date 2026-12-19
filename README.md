# D'où vient la dette publique ? Replication and critical evaluation

Replication of the quantitative core of **Cédric Rogé (2026), *D'où vient la dette publique ? Un audit de la dette publique de la France*, Les Économistes Atterrés, Nov./Dec. 2026** (`docs/rapport_dette_2026_atterres_Cedric-Roge.pdf`), and of the figures popularised in Clémence Guetté's 3 Dec. 2026 Instagram carousel.

**Data.** INSEE, *Comptes nationaux annuels, base 2020* (tables 1.101–1.103, 3.101, 3.102, 3.201; data through 2025, 2025 provisional) · IMF, *World Economic Outlook*, October 2026 (general government gross debt, % GDP, 2025). Links: <https://www.insee.fr/fr/statistiques/> (comptes nationaux annuels) and <https://www.imf.org/en/Publications/WEO>.

## Reproduce

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt   # venv already provided in this box
.venv/bin/python run_all.py
```
Outputs: `data/processed/*.csv` (panel 1978–2025, Tableau 11 annual measures), `output/tables/*.csv` (replication comparisons, scenario paths), `output/figures/fig1…fig5*.png`. Code: `src/load_data.py` (parsing + external inputs), `src/replicate_audit.py` (Annexe 1 decomposition, trend growth, scenarios), `src/make_figures.py`.

## What is implemented

* **Annexe 1 (accounting identity).** Δd_t = d_{t−1}(r_t−g_t)/(1+g_t) − sprim_t + sfa_t, with apparent rate i = D41_t / D_{t−1}, real rate deflated by the GDP price, stock-flow adjustment (SFA) as residual.
* **Trend growth.** OLS of real GDP growth on a time trend, 1980–2025 excluding 1993, 2008, 2009, 2020, 2021. Crisis-free GDP = trend path calibrated to a zero mean gap over 1980–2007, valued at the observed deflator.
* **Scenarios (Annexe 2).** Simulated debt = previous simulated debt × (1+i*) − primary balance* + observed SFA (€). Rate scenario: i* consistent with real rate = trend growth. Crisis scenario: revenue keeps its observed GDP share; ex-interest spending = observed share × observed GDP corrected by the gap seen 3 years earlier, − 0.05 × gap × GDP*, − Cour des comptes emergency spending (27 Md€ for 2009–10 split 29/5.3; 66.8/83.5/54.3/28.6/9.7 Md€ for 2020–24). Tax scenario: revenue corrected for the cumulated net measures of Tableau 11 since 2000 (or 1990).

## Replication results

Debt, % of GDP (ours / Rogé 2026). 2025 gap = observed − scenario.

| Item | Ours | Rogé (2026) | Carousel (as described in the brief)¹ |
|---|---|---|---|
| Debt 1980 → 2025 (S13) | 21.3 → 115.7 | 21.3 → 115.7 | 21.3 → 115.7 |
| State debt 2025 (S13111) | 94.4 | 94.4 | – |
| Trend growth 1980 / 2025; slope | 2.50 % / 1.55 %; −0.0211 | 2.50 / 1.55; −0.021 | – |
| GDP below crisis-free path 2012/2019/2025 | 4.5 / 7.0 / 10.7 % | 4.5 / 7 / 10.7 % | – |
| Tableau 5 (1980–2012 / 2012–25 / 1980–25): Δd, primary deficits, snowball, SFA | 70.4/24.2/24.3/21.9 · 23.9/37.4/−13.4/−0.1 · 94.4/61.7/10.9/21.8 | identical | – |
| Tableau 9 (2008–13, 2020, 2021–23, 2024–25): Δd | +29.1, +16.7, −5.4, +6.2 (all components match) | identical | – |
| Ex-interest spending, % GDP 2000 → 2025 | 49.7 → 55.1 | 49.7 → 55.1 | – |
| … vs crisis-free trend GDP, ex-support | 50.9 → 49.2 | 50.9 → 49.2 | – |
| **Tableau 12, 2025 debt:** interest = trend growth | 112.0 (gap 3.7) | 112.0 (3.7) | – |
| No crises, no support measures | 74.5 (gap 41.2) | 73.8 (41.9) | "~74 %" |
| No net tax measures since 2000 | 76.3 (gap 39.4) | 73.2 (42.5) | "42.5 pts", "~73 %" |
| Rates + crises | 68.2 | 67.5 | – |
| All three | 26.8 | 22.8 | – |
| **Tableau 20, 2025 debt:** rate capped at trend growth | 93.6 | 93.6 | – |
| Real rate 2 % | 114.1 | 114.1 | – |
| No crises, support kept | 83.3 | 83.3 | – |
| No crises, unchanged GDP shares | 98.6 | 97.5 | – |
| No crises, spending at observed level | 22.0 | 22.0 | – |
| No tax measures since **1990** | 147.8 (effect **+32.2**) | 144.2 (**+28.5**) | not mentioned |
| Only tax cuts since 2000 undone | 12.5 | 9.5 | – |
| Three factors, measures since 1990 | 101.7 | 97.2 | – |

¹ The carousel images were not available in this environment; the carousel column reproduces only the claims given in the task brief (1980 and 2025 debt, 42.5 pts from tax measures attributed to cuts for rich households and large firms, counterfactual ≈ 73–74 %). Verify against the original slides.

**Discrepancies and their cause.**
* Everything that depends only on INSEE data (Tableaux 5, 9, trend, rate scenarios, "spending at observed level") reproduces to the decimal.
* **Tableau 11 is only published as sub-period totals.** The DG Trésor DT 2025/2 annual series could not be downloaded, so each total is spread evenly over its sub-period (`data/processed/fiscal_measures_tableau11.csv`); 1990–97 uses the year-to-year shape of the compulsory-levy ratio from T_3201, rescaled to Rogé's +2.4. Totals are asserted (+0.7 since 1990, −1.7 since 2000). All tax-scenario gaps (≤ 3.6 pts in 2025, 4.5 for the combined 1990 case; 2007 checkpoint 49.8 vs 48.7) trace back to this timing assumption, and propagate into the "three factors" row (26.8 vs 22.8).
* Crisis scenarios are 0.7–1.1 pts above Rogé in 2025 although "support kept" matches exactly: the removed emergency spending has a slightly larger effect in his run (he reports ≈ 9.5 pts, we get 8.8). The cause is not documented in the report.
* Two implementation choices were inferred, since the text does not spell them out, because they reproduce Rogé's checkpoints: (i) simulations start from the observed 1980 stock, with the first replaced rate in 1981; (ii) the pre-1980 lagged gap is set to the 1980 gap.

## Methodological assessment and economic critique

### What holds up
1. **The accounting is sound and fully reproducible.** Using INSEE base 2020, the decomposition of the 94-point rise (+61.7 primary deficits, +10.9 snowball, +21.8 SFA) is an exact identity and matches to the decimal. The SFA (+21.8 pts, mostly financial asset acquisitions) is as large as the 1980–2025 snowball effect and deserves more attention than it gets.
2. **The denominator effect is real.** Trend growth falls from 2.5 % to 1.55 %; real GDP in 2025 is 10.7 % below the extrapolated path. Ex-interest spending rises from 49.7 % to 55.1 % of observed GDP but is flat-to-down (50.9 → 49.2 %) against crisis-free GDP: spending "drift" since 2000 is smaller than the headline ratio suggests, *conditional on accepting the counterfactual GDP path*.
3. **The symmetric interest-rate rule is the defensible choice.** Counting only years when the real rate exceeds growth (the 2014 logic) gives a 22-point effect in 2025; netting low-rate years (2015–23) leaves 3.7 points. Rogé is explicit that the 2014 "snowball" claim does not survive. Note the corollary: the snowball was favourable since 2012 (−13.4 pts) and 2025 is the first year it turns neutral/positive (+0.1), so this protection is not permanent.

### Sensitivities in Annexe 2 that the carousel does not carry
* **Start date of tax measures: sign flip.** Since 2000, net measures explain −42.5 pts (debt would be lower); since 1990, +28.5 (Rogé) / +32.2 (our annualisation), i.e. debt would be *higher* without them. Rogé's reason for choosing 2000 (the 1990s series is only a proxy: ΔTPO, which includes spontaneous revenue growth) is fair, but a 10-year change in start date moves the result by ~70 points. It also means the 42.5 is a statement about a window that begins after the 1990s hikes, not a robust property of French fiscal policy.
* **Crisis effect: 17–94 pts.** Depending on how spending adjusts to lower GDP (immediately/unchanged shares, 3-year lag, never): 17.1 / 41.2 / 93.7 (Rogé: 18 / 42 / 94). The headline 42 depends on an arbitrary lag. The "never adjusts" case is not a policy counterfactual, but the range shows the answer is mostly a *modelling assumption*.
* **Counterfactual GDP.** The crisis-free path assumes the 2008 and 2020 crises each leave permanent level losses summing to 10.7 %; Rogé flags this as "élevé" himself. A trend fitted on 1980–2025 excluding crisis years also bakes in productivity slowdown not obviously caused by the crises (the demographic and productivity slowdown predates 2008).
* **Combination.** Effects are not additive (rates + crises + tax = 92.9 reported, 88.9 here), and the headline "23 %" mixes the three assumptions above.

### Simplifications and distortions between report and carousel
* **Attribution.** The 42.5 pts is the net of *all* new compulsory-levy measures since 2000 (cuts −7.2 pts of GDP, hikes +5.5 pts, per Tableau 11 totals). Rogé himself says cuts fell mainly on top-bracket income tax, capital taxation, corporate tax and employer contributions, but also includes the housing-tax abolition (all households, though mostly benefiting the better-off per Rogé); hikes weighed on households through CSG and VAT. Labelling the whole 42.5 as "tax cuts for the richest households and large firms" goes beyond what the number measures. Measures are also not classified by incidence in Tableau 11.
* **Static partial-equilibrium accounting.** Scenarios change one factor at a time at observed growth and observed interest rates. No fiscal multiplier (Rogé's boxed note and Annexe 3 argue that they matter, and the 2011–13 argument implies tax hikes may *raise* the ratio if m > 0.67), no sovereign risk premium (a debt 40 pts lower would probably lower rates, a debt that high with higher taxes could raise them), no behavioural response of the tax base. Signs of these omitted effects differ across scenarios, so there is no reason to think the net bias is small or favourable.
* **Counterfactual debt of ~73–74 %.** It is a conditional quantity: *if* output followed the trend, *if* spending lagged 3 years, *if* no emergency spending, and *with the observed* interest bill and SFA. It should not be presented as "what the debt would be", nor compared on a like-for-like basis with the IMF values in `fig5` without noting that the other countries' observed debts also embed crises (the comparison is illustrative: Germany at 63 % and France at ~74 % counterfactual are not both "crisis-free").
* **Revenue side asymmetry.** The "no-tax-measures" scenario holds spending fixed, whereas the "crisis" scenario lets spending adjust. Both choices are internally defensible but make the two effects not directly comparable.
* **Data caveats.** 2025 INSEE figures are provisional; INSEE and IMF differ slightly for France (115.7 vs 115.5).

**Bottom line.** The report's arithmetic replicates and its Annexe 2 is candid; its central message (debt since 2000 is not driven by spending drift) is *consistent with* the data under its stated assumptions, but the magnitudes (42 pts per factor) are assumption-dependent by factors of 2–5, and the carousel's single-figure, single-cause framing drops those qualifications.

## Limitations of this replication
Tableau 11 annual values are approximated (see above); Tableau 13 and the 2014-method Tableaux 21–22 are not replicated; the carousel itself was not inspected.
