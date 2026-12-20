# French public debt: what the data says, what the literature has (and hasn't) identified, and four experiments to run

*Prepared for Hugues Esclapez (M2 Economics & Data Science, Aix-Marseille / FERDI). Numbers in §1 come from this repo's INSEE base 2020 replication (`output/tables/*.csv`). Every paper cited in §2–§4 was fetched live from OpenAlex and sits in `data/processed/openalex_french_debt_corpus.csv` (built by `src/openalex_lit_review.py`); each citation carries its DOI or OpenAlex URL. Characterisations of papers rely only on the title and the abstract snippet stored in the CSV; where OpenAlex returned no abstract this is flagged ("title only"). Nothing here is cited from memory.*

---

## 1. What the Data Concretely Says

**Decomposition (INSEE base 2020, `decomposition_tableau5.csv`).** Debt rose from 21.3% to 115.7% of GDP, +94.4 pts over 1980–2025:

| Period | Δ debt | Primary deficits | Snowball (r–g) | SFA |
|---|---|---|---|---|
| 1980–2012 | +70.4 | +24.2 | +24.3 | +21.9 |
| 2012–2025 | +23.9 | +37.4 | **−13.4** | −0.1 |
| 1980–2025 | **+94.4** | **+61.7** | **+10.9** | **+21.8** |

Three readings follow.
- **Primary deficits are the dominant accumulator** (+61.7 of 94.4). The post-2012 phase is pure primary-deficit accumulation (+37.4) masked by a favourable snowball (−13.4). That cushion was a low-rate artefact, not a policy result, and it is gone (the snowball turns neutral in 2025).
- **The net snowball is small over the whole period (+10.9)**: strongly adverse until 2012 (+24.3), strongly favourable after. "Interest charges explain the debt" and "interest rates don't matter" are both wrong depending on the window.
- **The SFA (+21.8 pts, almost all before 2012) is as large as twice the net snowball** and is rarely discussed in the debate (mostly financial-asset acquisitions, per the README).

**Crisis episodes (`crisis_episodes_tableau9.csv`).**

| Episode | Δ debt | Primary deficit | Snowball | SFA |
|---|---|---|---|---|
| 2008–2013 | +29.1 | +17.8 | +8.1 | +3.2 |
| 2020 | +16.7 | +7.7 | +6.1 | +3.0 |
| 2021–2023 | −5.4 | +11.5 | −16.8 | −0.1 |
| 2024–2025 | +6.2 | +6.6 | −1.6 | +1.2 |

Crises explain about +45.8 pts gross (2008–13 and 2020), partly reversed by the inflation-driven snowball of 2021–23 (−16.8, even with a +11.5 primary deficit). 2024–25 resumes upward drift with a primary deficit (+6.6) that the snowball no longer offsets.

**Spending (`expenditure_ex_interest.csv`).** Ex-interest spending moves from 49.7% (2000) to 55.1% (2025) of observed GDP, but from 50.9% to 49.2% of crisis-free trend GDP. The "spending drift" is mostly a denominator effect *conditional on accepting the trend-GDP counterfactual* (trend growth 2.50% → 1.55%, GDP 10.7% below the extrapolated path), which is itself assumption-laden and partly reflects a pre-2008 productivity slowdown.

**Sensitivity (`sensitivity_tableau20.csv`, `replication_comparison.csv`).** The headline tax counterfactual is a start-date artefact: cumulating net tax measures **since 2000** gives 2025 debt of 76.3% (ours; Rogé 73.2%), i.e. −39.4 (Rogé −42.5) pts versus observed. **Since 1990** it gives 147.8% (Rogé 144.2%), a +32.2 (Rogé **+28.5**) pts effect, a sign flip of ~70 pts from a ten-year change of window. The crisis effect ranges from 17.1 to 93.7 pts depending on how spending adjusts. Our tax scenarios differ from Rogé's by up to 3.6 pts because Tableau 11 is only published as sub-period totals.

**Cutting through both narratives.**
- *Against "debt = spending drift / profligacy":* ex-interest spending is flat against crisis-free GDP, and the 2012–25 snowball was favourable.
- *Against "debt = tax cuts for the rich" (single-cause carousel framing):* the 42.5-pt figure nets *all* post-2000 measures (cuts −7.2 pts of GDP, hikes +5.5, per Tableau 11 totals), is not classified by incidence, holds spending fixed and flips sign if the start year moves to 1990.
- *What survives both:* accumulated primary deficits, driven by two large crises plus a persistent revenue/spending gap, with a sizeable SFA. The causal magnitudes of tax policy, multipliers and risk premia are exactly what an accounting identity cannot deliver. That is the gap the rest of this memo addresses.

---

## 2. Structured OpenAlex Literature Review

### 2.1 Corpus

**246 unique papers** (no duplicate OpenAlex IDs or DOIs).

| Theme | Papers | Median cites | Max cites | Years | Of which 2020–26 |
|---|---|---|---|---|---|
| 1_debt_dynamics_sustainability | 78 | 12.5 | 691 | 2000–2026 | 23 |
| 2_tax_reforms_fiscal_multipliers | 37 | 3.0 | 61 | 2013–2026 | 21 |
| 3_sovereign_spreads_oat_market | 84 | 5.5 | 386 | 2003–2026 | 62 |
| 4_subnational_local_debt | 47 | 7.0 | 168 | 1995–2026 | 16 |

Retrieval: 16 OpenAlex `/works` queries (4 per theme, 50 results each), filtered on a field/subfield test (economics, finance, business, public administration, political science and similar), a France/euro-area anchor in title+abstract (France/French-only for themes 2 and 4), theme keywords, year ≥ 1990, and removal of Zenodo/Research Square/IMF country-report/OECD-survey records. Deduplicated on OpenAlex ID and DOI. Two caveats: OpenAlex relevance ranking retains euro-area panels that include France, and the corpus is a *discovery sample*, not an exhaustive census; absence of a paper below means "not retrieved", not "does not exist".

### 2.2 Theme 1: Debt dynamics, sustainability, multipliers

The corpus is dominated by **euro-area multiplier and spillover work using structural models**: Tobias J. Cwik et al. (2011), *Keynesian government spending multipliers and spillovers in the euro area*, Economic Policy, 206 cites, <https://doi.org/10.1111/j.1468-0327.2011.00268.x> evaluates the 2009–10 euro-area stimulus packages with model-comparison methods and asks whether multipliers exceed one; Günter Coenen et al. (2012), *Fiscal Policy and the Great Recession in the Euro Area*, American Economic Review, 175 cites, <https://doi.org/10.1257/aer.102.3.71> uses an extended ECB New Area-Wide Model and estimates discretionary fiscal measures raised annualised GDP growth by up to 1.6 pts in the Great Recession; Patrick Fève et al. (2015), *On the size of the government spending multiplier in the euro area*, Oxford Economic Papers, 22 cites, <https://doi.org/10.1093/oep/gpv025> shows through an estimated DSGE that the range of multipliers hinges on omitted interactions (consumption–spending complementarity, endogenous spending). Lorenzo Forni et al. (2008), *The general equilibrium effects of fiscal policy: Estimates for the Euro area*, Journal of Public Economics, 691 cites, <https://doi.org/10.1016/j.jpubeco.2008.09.010> (the corpus's most-cited record; OpenAlex returned no abstract, title only) is a general-equilibrium estimation for the euro area. Two papers are the *Blanchard-Perotti*-type work closest to France: Guillaume Cléaud et al. (2017), *The Size and Evolution of the Government Spending Multiplier in France*, Annals of Economics and Statistics, 33 cites, <https://doi.org/10.15609/annaeconstat2009.127.0095> (government-spending multiplier in France, SVAR identification following Blanchard–Perotti per the abstract) and Jérôme Creel et al. (2026), *From Okun's Law to Fiscal Multipliers in France and Italy*, Public Finance Review, 0 cites, <https://doi.org/10.1177/10911421261418408> (a new Okun-law-based measure of fiscal stance applied to France and Italy).

On **French sustainability proper**, the corpus is thin and mostly accounting/time-series: Jean Boissinot et al. (2004), *Public debt sustainability : some results on the French case*, HAL, 11 cites, <https://openalex.org/W1530260504> (intertemporal budget constraint, French case), Gilles Dufrénot et al. (2012), *Public Debt Ratio and its Determinants in France Since 1890 Does Econometrics Supports the Historical Evidence?*, SSRN Electronic Journal, 22 cites, <https://doi.org/10.2139/ssrn.2103515> (determinants of the French debt ratio since 1890; title only), Balázs Égert (2011), *Bringing French Public Debt Down: The Options for Fiscal Consolidation*, OECD Economics Department working papers, 6 cites, <https://doi.org/10.1787/5kgdpn1hhc7k-en> (OECD consolidation options), Xavier Ragot (2021), *More or less public debt in France?*, n/a, 14 cites, <https://openalex.org/W3209335394> (fiscal space under low rates, a policy brief), and the 2024–25 documents Thomas Philippon et al. (2024), *Putting French public finances on a sustainable footing*, Notes du conseil d’analyse économique, 0 cites, <https://doi.org/10.3917/ncae.082.0001> (title only) and Kéa Baret et al. (2025), *Quantifying Uncertainty in France's Debt Trajectory: A VAR-Based Analysis*, SSRN Electronic Journal, 4 cites, <https://doi.org/10.2139/ssrn.5764302> (VAR-based uncertainty around France's debt trajectory; title only). Philipp Heimberger et al. (2024), *Debt Sustainability Analysis in Reformed EU Fiscal Rules: The Effect of Fiscal Consolidation on Growth and Public Debt Ratios*, Intereconomics, 43 cites, <https://doi.org/10.2478/ie-2024-0055> argues the constant 0.75 multiplier assumed in EU debt-sustainability analysis is unjustified and shows that debt paths are sensitive to it, which ties directly to the multiplier sensitivity in §1. Christophe Blot et al. (2015), *Fiscal Consolidation, Public Debt and Output Dynamics in the Euro Area: lessons from a simple model with time-varying fiscal multipliers*, Revue d économie politique, 21 cites, <https://doi.org/10.3917/redp.246.0953> simulates a 11-country euro-area model of consolidation, debt and output (title/abstract in French).

*Identification verdict:* credible *causal* evidence on how French debt reacts to specific policy changes is nearly absent here; the work is macro-structural (DSGE/NAWM), aggregate SVAR, or debt-sustainability accounting.

### 2.3 Theme 2: French tax reforms, firm and household responses

This is the theme where **French administrative data deliver genuine quasi-experiments**, but at the micro/firm level and almost never connected to the public-debt aggregate:
- Adrien Matray (2022), *Dividend Taxes, Firm Growth, and the Allocation of Capital*, National Bureau of Economic Research, 10 cites, <https://doi.org/10.3386/w30099>: the 2013 three-fold increase in the dividend tax; administrative data on the universe of firms 2008–17 in a quasi-experimental design; firms cut dividends and accumulated capital and labour, raising revenues.
- Marie-Noëlle Lefebvre et al. (2022), *Wealth and Income Responses to Dividend Taxation : Evidence from France*, HAL, 1 cites, <https://openalex.org/W4310294438>: same 2013 reform, difference-in-differences on wealth-tax-liable households; dividend payouts fall.
- Fabrice Gilles et al. (2018), *Evaluating the impact of firm tax credits. Results from the French natural experiment CICE*, HAL, 28 cites, <https://openalex.org/W2890247538>: the CICE payroll tax credit (≈2 GDP points) exploiting treatment-intensity variation across firms (treatment-intensity approach per the abstract).
- Nicolas Yol (2026), *Estimating the Effects of a French Reform on Employment Using a Macrosectoral Approach*, Kyklos, 0 cites, <https://doi.org/10.1111/kykl.70089>: CICE employment effects with a macro-sectoral approach, and Raphaël A. Espinoza et al. (2014), *Labor Tax Cuts and Employment: A General Equilibrium Approach for France*, IMF Working Paper, 13 cites, <https://doi.org/10.5089/9781498328197.001> (labour-tax-cut effects in a general-equilibrium model, IMF).
- Félix Paquier et al. (2022), *Impacts of the 2018 Household Capital Tax Reforms on Inequalities in France: A Microsimulation Evaluation*, Economie et Statistique / Economics and Statistics, 5 cites, <https://doi.org/10.24187/ecostat.2022.530.2066>: microsimulation of the 2018 ISF→IFI, PFU and CSG capital-tax reforms on inequality and public finances; Laurent Bach et al. (2025), *Do Billionaires Pay Taxes?*, HAL, 18 cites, <https://openalex.org/W4417476430>: tax records linked to controlled corporations to measure effective taxation of billionaires.
- Antoine Bozio et al. (2016), *Taxes and Technological Determinants of Wage Inequalities: France 1976-2010*, HAL, 31 cites, <https://openalex.org/W2347144618> and Antoine Bozio et al. (2020), *The Contribution of Payroll Taxation to Wage Inequality in France*, SSRN Electronic Journal, 23 cites, <https://doi.org/10.2139/ssrn.3620632>: payroll-tax design and wage inequality; Clément Carbonnier et al. (2016), *Tax cuts or social investment? Evaluating the opportunity cost of French employment strategy*, Cambridge Journal of Economics, 34 cites, <https://doi.org/10.1093/cje/bev080>: a systematic review of the efficiency of French tax-expenditure employment programmes; Mathias André et al. (2015), *French Public Finances through the Financial Crisis: It's a Long Way to Recovery*, Fiscal Studies, 9 cites, <https://doi.org/10.1111/j.1475-5890.2015.12075>: IFS review of French public finances through the crisis.

*Identification verdict:* strong micro-DiD on dividends and CICE; the 2018 wealth-tax reform is evaluated by *microsimulation* (static, no behavioural response), not an ex-post quasi-experiment, in the retrieved sample; no retrieved paper estimates a *revenue* feedback or *debt-level* effect of French tax reforms, and none follows the narrative fiscal-shock approach for France (the query for it returned almost nothing retained).

### 2.4 Theme 3: OAT spreads and the sovereign bond market

This is the most event-study-friendly theme but is almost wholly **euro-area panel work in which France is one country among 10–11**:
- *Announcement event studies:* Annika Havlik et al. (2021), *Dispelling the shadow of fiscal dominance? Fiscal and monetary announcement effects for euro area sovereign spreads in the corona pandemic*, Journal of International Money and Finance, 36 cites, <https://doi.org/10.1016/j.jimonfin.2021.102578> (event-study regressions: monetary announcements compress spreads more than fiscal ones, PEPP the most); Frederik Neugebauer et al. (2024), *Effects of the ECB’s communication on government bond spreads*, Journal of International Money and Finance, 7 cites, <https://doi.org/10.1016/j.jimonfin.2024.103041> (ECB communication on PEPP and spreads, 10 countries); Christophe Blot et al. (2021), *Are all Central Bank Asset Purchases the Same? Different Rationales, Different Effects*, HAL, 5 cites, <https://openalex.org/W4286848015> (PSPP vs PEPP: same assets, different stated rationale); Aymeric Ortmans et al. (2021), *COVID-induced sovereign risk in the euro area: When did the ECB stop the spread?*, European Economic Review, 56 cites, <https://doi.org/10.1016/j.euroecorev.2021.103809> (COVID sovereign risk and when the ECB stopped the spread; title only); George Hondroyiannis et al. (2022), *The effect of Eurosystem asset purchase programmes on euro area sovereign bond yields during the COVID-19 pandemic*, Empirical Economics, 22 cites, <https://doi.org/10.1007/s00181-022-02225-5> (APP effects with time-varying coefficients, 11 sovereigns).
- *Drivers and fragmentation:* Pablo Burriel et al. (2024), *Estimating the contribution of macroeconomic factors to sovereign bond spreads in the euro area*, Documentos de trabajo/Documento de trabajo - Banco de España, Servicio de Estudios, 22 cites, <https://doi.org/10.53479/36257> (macro-fundamental benchmark for spreads, "thick modelling"); Alicia Aguilar (2025), *Beyond fragmentation: unraveling the drivers of yield divergence in the euro area*, Documentos de trabajo/Documento de trabajo - Banco de España, Servicio de Estudios, 1 cites, <https://doi.org/10.53479/39645> (high-frequency sovereign fragmentation index); Ivo J.M. Arnold (2024), *The effect of fragmentation risk on monetary conditions in the euro area*, Journal of International Money and Finance, 8 cites, <https://doi.org/10.1016/j.jimonfin.2024.103109> (output effects of fragmentation); Luca Fanelli et al. (2022), *Sovereign spreads and unconventional monetary policy in the Euro area: A tale of three shocks*, European Economic Review, 16 cites, <https://doi.org/10.1016/j.euroecorev.2022.104281> (spreads and unconventional policy; title only); Mark Hallerberg et al. (2008), *Fiscal institutions, fiscal policy and sovereign risk premia in EMU*, Public Choice, 238 cites, <https://doi.org/10.1007/s11127-008-9301-2> and Marta Gómez‐Puig et al. (2014), *An update on EMU sovereign yield spread drivers in times of crisis: A panel data analysis*, The North American Journal of Economics and Finance, 76 cites, <https://doi.org/10.1016/j.najef.2014.09.003> (fiscal institutions and spread drivers in EMU).
- *France-specific:* Olesya V. Grishchenko et al. (2020), *Fuel up with OATmeals! The case of the French nominal yield curve*, The Journal of Finance and Data Science, 7 cites, <https://doi.org/10.1016/j.jfds.2020.07.001> builds the French nominal OAT yield curve (1987–2018) with Svensson methodology; Veronika Grimm et al. (2023), *Government bond rates and interest expenditure of large euro area member states: A scenario analysis*, International Finance, 6 cites, <https://doi.org/10.1111/infi.12434> projects interest expenditures for Germany, France, Italy, Spain after the 2022 rate surge; Pierpaolo Benigno et al. (2022), *The ECB's asset purchase programme: Theory, effects, and risks*, Journal of Economic Surveys, 31 cites, <https://doi.org/10.1111/joes.12521> surveys APP theory, effects and risks.

*Identification verdict:* high-frequency identification exists for ECB actions; **no retrieved record identifies the effect of French domestic budget or political events** (2024 dissolution, 49.3, rating actions) on OAT-Bund spreads. A keyword check of the corpus for "dissolution", "49.3" and "2024" within theme 3 returned only ECB-communication papers.

### 2.5 Theme 4: Subnational and local debt

French local-finance work in the corpus is mostly **tax-competition and political-economy** studies with reduced-form or spatial designs:
- Tidiane Ly et al. (2019), *Local Taxation and Tax Base Mobility: Evidence from a Business Tax Reform in France*, Regional Science and Urban Economics, 33 cites, <https://doi.org/10.1016/j.regsciurbeco.2019.01.010> (local taxation and tax-base mobility, business-tax reform in France; no abstract, title only); Emmanuelle Reulier et al. (2008), *Regional Tax Competition: Evidence from French Regions*, Regional Studies, 30 cites, <https://doi.org/10.1080/00343400801932334> (regional tax competition, French regions); Éric Dubois et al. (2007), *The Effects of Politics on Local Tax Setting: Evidence from France*, Urban Studies, 28 cites, <https://doi.org/10.1080/00420980701373487> (politics and departmental tax setting, 1999 cross-section); Marie Estelle Binet (2003), *Testing for fiscal competition among French municipalities: Granger causality evidence in a dynamic panel data model*, Papers of the Regional Science Association, 16 cites, <https://doi.org/10.1111/j.1435-5597.2003.tb00014.x> (Granger tests of municipal fiscal competition).
- *Borrowing:* Philippe Frouté (2021), *French Local Government Borrowing’s Spatial Effects: A Spatial Panel Data Analysis of French Metropolitan Departments*, Revue d économie politique, 7 cites, <https://doi.org/10.3917/redp.311.0095> (spatial panel of the 96 metropolitan départements, 2005–17, determinants of borrowing); Maxime Fajeau et al. (2026), *Financial innovation and local governments investment*, International Review of Law and Economics, 2 cites, <https://doi.org/10.1016/j.irle.2026.106323> (debt vs tax financing of local investment under fiscal rules and market access, a transaction-cost framing).
- *Grants and politics:* Brice Fabre (2017), *Political Colleagues Matter: The Impact of Multiple Office-Holding on Intergovernmental Grants*, HAL, 6 cites, <https://openalex.org/W3212496215> (close electoral races: multiple office-holders and département grants to municipalities); Touria Jaaidane et al. (2022), *The effects of inter-municipal cooperation and central grant allocation on the size of the French local public sector*, European Journal of Political Economy, 16 cites, <https://doi.org/10.1016/j.ejpoleco.2022.102271> (inter-municipal cooperation and central grants; title only); Jules Ducept et al. (2024), *The Political Economy of Green Transition: Evidence from EU Allocation to French Municipalities*, HAL, 0 cites, <https://openalex.org/W4406091171> (EU green-fund allocation to 980 municipalities); Benoît Le Maux et al. (2026), *Effects of council size under a majority bonus: Evidence from French municipalities*, European Journal of Political Economy, 0 cites, <https://doi.org/10.1016/j.ejpoleco.2026.102817> (council size under majority bonus, French municipalities; title only); Nur Bilge (2026), *Balancing the Books: Immigration and Local Finances in France*, SSRN Electronic Journal, 0 cites, <https://doi.org/10.2139/ssrn.6169854> (immigration and local finances; title only).
- *Austerity:* Félix Adisson et al. (2019), *Four types of urban austerity: Public land privatisations in French and Italian cities*, Urban Studies, 80 cites, <https://doi.org/10.1177/0042098019827517> (public-land privatisation as urban austerity, qualitative comparative).

*Identification verdict:* the retrieved sample contains **no evaluation of the DGF cuts (2014–17), the taxe d'habitation abolition, or structured-loan ("emprunts toxiques") exposure**; a keyword search of titles/abstracts for "dotation", "DGF", "grant cut", "toxic", "structured loan" matched only Philippe Frouté (2021), *French Local Government Borrowing’s Spatial Effects: A Spatial Panel Data Analysis of French Metropolitan Departments*, Revue d économie politique, 7 cites, <https://doi.org/10.3917/redp.311.0095> (and only for "emprunt"). Either the literature is thin or it is published in French outlets/OFGL reports that OpenAlex search surfaced poorly. Verify before claiming novelty (see §4 caveats).

### 2.6 Flagship verified papers

| Paper | Venue | Cites | Design (per abstract/title) | Link |
|---|---|---|---|---|
| Guillaume Cléaud et al. (2017), The Size and Evolution of the Government Spending Multiplier in France | Annals of Economics and Statistics | 33 | SVAR (Blanchard–Perotti), France spending multiplier | <https://doi.org/10.15609/annaeconstat2009.127.0095> |
| Günter Coenen et al. (2012), Fiscal Policy and the Great Recession in the Euro Area | American Economic Review | 175 | Estimated DSGE (NAWM), euro area | <https://doi.org/10.1257/aer.102.3.71> |
| Philipp Heimberger et al. (2024), Debt Sustainability Analysis in Reformed EU Fiscal Rules: The Effect of Fiscal Consolidation on Growth and Public Debt Ratios | Intereconomics | 43 | DSA sensitivity to multiplier assumptions | <https://doi.org/10.2478/ie-2024-0055> |
| Patrick Fève et al. (2015), On the size of the government spending multiplier in the euro area | Oxford Economic Papers | 22 | Estimated DSGE, multiplier range | <https://doi.org/10.1093/oep/gpv025> |
| Adrien Matray (2022), Dividend Taxes, Firm Growth, and the Allocation of Capital | National Bureau of Economic Research | 10 | Quasi-experiment, 2013 dividend tax, universe of firms | <https://doi.org/10.3386/w30099> |
| Marie-Noëlle Lefebvre et al. (2022), Wealth and Income Responses to Dividend Taxation : Evidence from France | HAL | 1 | DiD, 2013 dividend tax, wealth-tax households | <https://openalex.org/W4310294438> |
| Fabrice Gilles et al. (2018), Evaluating the impact of firm tax credits. Results from the French natural experiment CICE | HAL | 28 | CICE treatment-intensity design | <https://openalex.org/W2890247538> |
| Félix Paquier et al. (2022), Impacts of the 2018 Household Capital Tax Reforms on Inequalities in France: A Microsimulation Evaluation | Economie et Statistique / Economics and Statistics | 5 | Microsimulation, 2018 capital-tax reforms | <https://doi.org/10.24187/ecostat.2022.530.2066> |
| Annika Havlik et al. (2021), Dispelling the shadow of fiscal dominance? Fiscal and monetary announcement effects for euro area sovereign spreads in the corona pandemic | Journal of International Money and Finance | 36 | Event study, monetary vs fiscal announcements | <https://doi.org/10.1016/j.jimonfin.2021.102578> |
| Frederik Neugebauer et al. (2024), Effects of the ECB’s communication on government bond spreads | Journal of International Money and Finance | 7 | PEPP communication and spreads | <https://doi.org/10.1016/j.jimonfin.2024.103041> |
| Christophe Blot et al. (2021), Are all Central Bank Asset Purchases the Same? Different Rationales, Different Effects | HAL | 5 | PSPP vs PEPP comparison | <https://openalex.org/W4286848015> |
| Alicia Aguilar (2025), Beyond fragmentation: unraveling the drivers of yield divergence in the euro area | Documentos de trabajo/Documento de trabajo - Banco de España, Servicio de Estudios | 1 | High-frequency sovereign fragmentation index | <https://doi.org/10.53479/39645> |
| Olesya V. Grishchenko et al. (2020), Fuel up with OATmeals! The case of the French nominal yield curve | The Journal of Finance and Data Science | 7 | French OAT yield curve construction | <https://doi.org/10.1016/j.jfds.2020.07.001> |
| Philippe Frouté (2021), French Local Government Borrowing’s Spatial Effects: A Spatial Panel Data Analysis of French Metropolitan Departments | Revue d économie politique | 7 | Spatial panel, 96 départements | <https://doi.org/10.3917/redp.311.0095> |
| Brice Fabre (2017), Political Colleagues Matter: The Impact of Multiple Office-Holding on Intergovernmental Grants | HAL | 6 | Close-election design, grants to municipalities | <https://openalex.org/W3212496215> |
| Emmanuelle Reulier et al. (2008), Regional Tax Competition: Evidence from French Regions | Regional Studies | 30 | Spatial tax-competition, regions | <https://doi.org/10.1080/00343400801932334> |

---

## 3. Mapped Research Gaps

| Area | Where the corpus sits | What is missing (identification) |
|---|---|---|
| Debt dynamics and sustainability | Accounting, debt-sustainability analysis, VAR/DSGE (Jean Boissinot et al. 2004 <https://openalex.org/W1530260504>; Kéa Baret et al. 2025 <https://doi.org/10.2139/ssrn.5764302>; Philipp Heimberger et al. 2024 <https://doi.org/10.2478/ie-2024-0055>) | Causal link from *specific fiscal measures* to the debt ratio, net of macro feedback. §1 shows the accounting answer is assumption-bound (17–94 pts, −42.5 vs +28.5) |
| Multipliers | Aggregate SVAR for France (Guillaume Cléaud et al. 2017 <https://doi.org/10.15609/annaeconstat2009.127.0095>) and euro-area DSGE (Günter Coenen et al. 2012 <https://doi.org/10.1257/aer.102.3.71>) | Narrative or instrument-based identification for France, **local or regional multipliers**, and state-dependence; no retrieved synthetic-control or narrative-shock study |
| Tax reforms | Strong micro quasi-experiments (Adrien Matray 2022 <https://doi.org/10.3386/w30099>, Marie-Noëlle Lefebvre et al. 2022 <https://openalex.org/W4310294438>, Fabrice Gilles et al. 2018 <https://openalex.org/W2890247538>) | Aggregation step: firm/household responses → *net revenue and debt* effects. Wealth-tax reform only microsimulated in the retrieved set (Félix Paquier et al. 2022 <https://doi.org/10.24187/ecostat.2022.530.2066>) |
| OAT spreads | ECB-announcement event studies in panels (Annika Havlik et al. 2021 <https://doi.org/10.1016/j.jimonfin.2021.102578>, Frederik Neugebauer et al. 2024 <https://doi.org/10.1016/j.jimonfin.2024.103041>) | France-specific high-frequency identification of **domestic fiscal-political news**; investor-base heterogeneity for OAT |
| Local debt | Tax competition, grant politics (Brice Fabre 2017 <https://openalex.org/W3212496215>, Emmanuelle Reulier et al. 2008 <https://doi.org/10.1080/00343400801932334>); borrowing determinants (Philippe Frouté 2021 <https://doi.org/10.3917/redp.311.0095>) | Quasi-experimental evaluation of grant cuts and the taxe d'habitation reform on local debt, investment and tax rates (not surfaced in the retrieved sample) |
| Public opinion | None retrieved | Information/survey experiments on French citizens' debt perceptions and fiscal preferences; the political contest in §1 runs on *perceptions of causes* with no experimental evidence in the corpus |

Cross-cutting diagnosis: the corpus splits into (i) macro-accounting and structural models that are policy-relevant but identified by assumption, and (ii) clean micro-DiD that is internally valid but never aggregated to the debt ratio. The missing middle is **credible reduced-form evidence at the level where fiscal policy meets debt**: local governments, bond-market high-frequency windows, and revenue-relevant micro reforms with explicit fiscal-cost accounting.

---

## 4. Four Experiments / Quasi-Experiments (ranked by feasibility × originality)

Ranking: 1 and 2 are the best M2-thesis candidates (public data, strong designs); 3 is a solid paper but needs restricted data; 4 is the most original but needs funding and ethics.

### Design 1: Event study of French political and budget shocks on OAT–Bund spreads (rank 1, high feasibility)

**(a) Research question.** How much do dated domestic fiscal-political events (the June 2024 dissolution announcement, 49.3 uses, no-confidence votes, budget adoption/rejection dates, rating decisions) move the OAT–Bund 10y spread, and do effects persist or reverse once ECB policy news is controlled?

**(b) Identification and specification.** Intraday or daily event windows. For event *e* and window *w*: ΔSpread_{e,w} = α + β·Event_e + γ·ECBnews_{e,w} + δ·X_{e,w} + ε. Pooled version: ΔS_t = Σ_k β_k·1[event type k at t] + controls, with Italy/Spain/Belgium as placebo-comparison spreads (difference-in-event-study vs OAT). Heteroskedasticity-based identification when event-time contamination is a concern. Compare with the euro-area announcement-effect designs in Annika Havlik et al. 2021 <https://doi.org/10.1016/j.jimonfin.2021.102578> and Frederik Neugebauer et al. 2024 <https://doi.org/10.1016/j.jimonfin.2024.103041>.

**(c) Data.** Banque de France / ECB Data Portal daily 10y government yields (SDW series for FR and DE); Bloomberg/Refinitiv intraday if available through university access; Assemblée nationale and Sénat agenda/vote calendars and Journal officiel for 49.3 and censure motions; ECB press-release dates; rating-agency calendars (published by agencies).

**(d) Key assumption, threats, checks.** *Assumption:* news arrives inside the window and nothing else in the window moves OAT–Bund. *Threats:* anticipation (events leak or were priced earlier), confounding ECB/US macro releases, poor event dating. *Checks:* placebo dates, window-length sensitivity, intraday vs daily, comparison against Italian/Spanish spreads, pre-trend of spread volatility, exclude windows with ECB meetings.

**(e) 1-week feasibility test.** Day 1–2: pull daily FR/DE 10y from ECB Data Portal and code ~15 hand-dated events. Day 3–4: run the daily 1- and 3-day-window regressions, plus a placebo of 200 random dates. Day 5: check intraday data availability at AMU/FERDI. Go/no-go: effect estimate with sign/size distinguishable from the random-date distribution.

### Design 2: Municipal quasi-experiments: DGF cuts and the taxe d'habitation reform vs local debt (rank 2, high feasibility, strongest "French-data" originality)

**(a) Research question.** How did the 2014–2017 reduction of the dotation globale de fonctionnement (DGF) and the phased abolition of the taxe d'habitation on principal residences (2018–2023) change municipal borrowing, investment, local tax rates and debt?

**(b) Identification and specification.** (i) *Continuous-exposure DiD:* exposure_i = pre-reform DGF (or taxe d'habitation base) per capita; Y_{it} = α_i + λ_t + β·(Exposure_i × Post_t) + X_{it}'γ + ε_{it}, clustered by commune/EPCI. Event-study leads and lags. (ii) *Threshold RD/bunching:* rules that change at population cut-offs (check the exact legal thresholds in the DGF formulas before use). Close in spirit to the electoral-RD design in Brice Fabre 2017 <https://openalex.org/W3212496215> and the borrowing panel in Philippe Frouté 2021 <https://doi.org/10.3917/redp.311.0095>.

**(c) Data.** DGFiP *balances comptables des communes* (open data, data.gouv.fr and OFGL's open-data portal); DGCL DGF notifications by commune (data.gouv.fr "Dotation globale de fonctionnement" files); INSEE legal populations; DGFiP/REI local-tax files for bases and rates; DGCL *collectivites-locales.gouv.fr* fiscal data.

**(d) Key assumption, threats, checks.** *Assumption:* absent the reform, high- and low-exposure communes follow parallel trends. *Threats:* the DGF cut was proportional to revenue (exposure correlates with wealth), intercommunal mergers (EPCI reorganisations), the taxe d'habitation compensation mechanism (the state reimbursed communes, so effects on *revenue* are muted and operate through discipline/incentives), electoral cycles (March 2014 and 2020 elections). *Checks:* pre-trends, placebo outcomes (wage bill rigid items), exclusion of merged communes, heterogeneity by initial debt, synthetic DiD for large exposed units.

**(e) 1-week feasibility test.** Day 1–2: download 2008–2022 commune accounts for ~35,000 communes and DGF series; Day 3: build exposure and a balanced panel for communes > 1,000 inhabitants; Day 4–5: run the event-study of debt/capita and investment on exposure; check pre-trends. Go if pre-trend coefficients are flat.

### Design 3: Fiscal micro-reforms with synthetic DiD and an aggregation step (rank 3, medium feasibility)

**(a) Research question.** What was the *net budgetary cost* (static cost minus behavioural revenue feedback) of a French firm- or household-level tax reform: e.g. the 2013 dividend-tax increase or the CICE: how much of the headline cost was recovered through higher profits, employment and payroll?

**(b) Identification and specification.** Synthetic DiD on firm cohorts: Y_{it} = α_i + λ_t + τ·D_{it} + ε_{it} with unit weights ω_i and time weights λ_t chosen on pre-periods; outcomes: corporate-tax paid, payroll-tax paid, VAT, employment. The aggregation step converts τ to euros per firm and scales by eligible-firm counts to obtain a *fiscal-cost-recovery ratio*, linking to the debt arithmetic in §1. Builds on the firm-level evidence of Adrien Matray 2022 <https://doi.org/10.3386/w30099>, Fabrice Gilles et al. 2018 <https://openalex.org/W2890247538> and Marie-Noëlle Lefebvre et al. 2022 <https://openalex.org/W4310294438>.

**(c) Data.** Public: Banque de France FIBEN-derived aggregates and INSEE ESANE/FARE tables (aggregated); DGFiP corporate tax statistics (published statistical tables); **restricted**: firm-level FARE/DADS/FICUS through CASD (requires accreditation and a project application, typically weeks to months), which is the main feasibility risk.

**(d) Key assumption, threats, checks.** *Assumption:* untreated or less-treated firms provide the counterfactual. *Threats:* near-universal treatment (the CICE covers almost all firms, so contrasts rely on intensity), concurrent reforms (Pacte de responsabilité, CVAE cuts), macro shocks. *Checks:* intensity-based event study, placebo cohorts, leave-one-sector-out, sensitivity of τ to donor pool.

**(e) 1-week feasibility test.** Use the public aggregated tables (INSEE, DGFiP statistics) to build a sector-level panel (about 40 sectors × 2008–2019) with CICE exposure as payroll share ≤ 2.5 SMIC, run a sector-level event-study, and draft the CASD application in parallel. Go if sector-level exposure has enough variation.

### Design 4: Randomised survey/information experiment on debt perceptions and fiscal preferences (rank 4, lowest feasibility, highest novelty)

**(a) Research question.** Do French citizens' beliefs about the *causes* of the debt (spending drift vs tax cuts vs crises/interest) respond to neutral, sourced information from §1-type decompositions, and does this change support for taxes, spending cuts and fiscal rules?

**(b) Identification and specification.** Online randomised survey, representative quotas (age, sex, region, education, 2022 vote). Arms: control; "primary deficits vs snowball vs SFA" decomposition; "tax-cut attribution" framing; "crisis-free spending" framing; combined; plus a placebo information arm. Outcomes (incentivised where feasible): posterior beliefs, policy-preference index, donation/petition choice, a conjoint of budget packages. Y_i = α + Σ_k β_k·Arm_{ik} + X_i'γ + ε_i, with prior beliefs elicited pre-treatment and a 2–4 week follow-up for persistence.

**(c) Data.** Collected primary data via a panel provider; benchmarks from the Baromètre d'opinion (DREES), the ELIPSS panel (CDSP/Sciences Po), and the European Social Survey for priors; the arms' information comes from this repo's INSEE tables.

**(d) Key assumption, threats, checks.** *Assumption:* randomisation plus balanced pre-treatment covariates; information is the only difference across arms. *Threats:* experimenter demand, attrition in the follow-up, partisan motivated reasoning, ecological validity. *Checks:* pre-registration (OSF/AEA RCT registry), balance tests, Lee bounds for attrition, heterogeneity by prior beliefs and vote, a no-information placebo.

**(e) 1-week feasibility test.** Draft a 10-minute questionnaire, pre-register the primary outcomes, run a pilot of N≈150 on Prolific/Qualtrics, and check manipulation checks and belief updates. Go if the manipulation check moves posteriors measurably in the pilot.

---

### Caveats

- The literature mapping is based on 16 queries and a 246-paper corpus; absence from it is not proof of absence in the literature. Before claiming novelty on Designs 1 and 2, run a Google Scholar/RePEc/HAL check (French working papers and OFGL/DGCL reports are under-indexed in OpenAlex search).
- §1 numbers for the 2000/1990 tax scenarios inherit our annualisation of Tableau 11 (differences from Rogé up to 3.6 pts for 2025).
- Dataset names in §4(c) describe the *type* and public source (DGFiP, DGCL, OFGL, ECB Data Portal, CASD) and must be confirmed for the exact series IDs, years and licence before use. They are not drawn from the OpenAlex corpus.
