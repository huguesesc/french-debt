"""Build the 2-page A4 policy brief PDF: output/report_french_debt_audit.pdf."""
from __future__ import annotations

import base64
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "output" / "figures"
OUT_PDF = ROOT / "output" / "report_french_debt_audit.pdf"


def img_data_uri(filename: str) -> str:
    data = (FIG_DIR / filename).read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:image/png;base64,{b64}"


def build_html() -> str:
    fig1 = img_data_uri("fig1_dette_publique_etat_1978_2025.png")
    fig3 = img_data_uri("fig3_scenarios_contrefactuels_1980_2025.png")
    fig4 = img_data_uri("fig4_sensibilite_methodologique.png")
    fig5 = img_data_uri("fig5_comparaison_internationale_2025.png")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>French Public Debt Audit — Replication &amp; Evaluation</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 0;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  html, body {{
    width: 210mm;
    background: #ffffff;
    color: #1f2937;
    font-family: 'IBM Plex Sans', 'Inter', sans-serif;
    font-size: 8.3pt;
    line-height: 1.35;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  .page {{
    width: 210mm;
    height: 297mm;
    padding: 10mm 13mm 9mm 13mm;
    position: relative;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    page-break-after: always;
  }}

  .page:last-child {{
    page-break-after: auto;
  }}

  /* Top accent bar */
  .top-rule {{
    display: flex;
    height: 3.2px;
    margin-bottom: 6px;
  }}
  .top-rule .navy {{
    flex: 1;
    background: #1f3a5f;
  }}
  .top-rule .terra {{
    width: 34mm;
    background: #c8553d;
  }}

  .kicker-row {{
    display: flex;
    justify-content: space-evenly;
    align-items: center;
    font-size: 7.2pt;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #5b6472;
    margin-bottom: 4px;
  }}
  .kicker-row .tag {{
    color: #c8553d;
  }}

  h1 {{
    font-family: 'IBM Plex Serif', Georgia, serif;
    font-size: 15.2pt;
    font-weight: 700;
    line-height: 1.18;
    color: #1f3a5f;
    margin-bottom: 3px;
  }}

  .subtitle {{
    font-size: 8.55pt;
    color: #4b5563;
    margin-bottom: 5px;
  }}

  .meta-bar {{
    font-size: 7.05pt;
    color: #5b6472;
    border-top: 0.75px solid #d7dde6;
    border-bottom: 0.75px solid #d7dde6;
    padding: 3.5px 0;
    margin-bottom: 7.5px;
    display: flex;
    justify-content: space-evenly;
    align-items: center;
    gap: 10px;
  }}
  .meta-bar .right {{
    white-space: nowrap;
  }}
  .meta-bar strong {{
    color: #1f3a5f;
    font-weight: 600;
  }}

  /* Callout box */
  .callout {{
    background: #f4f7fa;
    border-left: 3.2px solid #1f3a5f;
    padding: 6.5px 9px;
    margin-bottom: 8.5px;
    font-size: 8.1pt;
    line-height: 1.35;
  }}
  .callout .label {{
    font-weight: 700;
    color: #1f3a5f;
    text-transform: uppercase;
    font-size: 7.2pt;
    letter-spacing: 0.06em;
    margin-right: 4px;
  }}

  h2 {{
    font-family: 'IBM Plex Serif', Georgia, serif;
    font-size: 10.4pt;
    font-weight: 700;
    color: #1f3a5f;
    border-bottom: 1px solid #d7dde6;
    padding-bottom: 2px;
    margin-bottom: 5px;
    margin-top: 1px;
    display: flex;
    align-items: baseline;
    gap: 6px;
  }}
  h2 .sec-num {{
    font-family: 'IBM Plex Sans', sans-serif;
    font-size: 7.9pt;
    font-weight: 700;
    color: #c8553d;
    letter-spacing: 0.04em;
  }}

  p {{
    margin-bottom: 5px;
    text-align: left;
  }}

  /* Table */
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.6pt;
    line-height: 1.25;
    margin: 5.5px 0 7px 0;
    font-variant-numeric: tabular-nums;
  }}
  thead th {{
    background: #1f3a5f;
    color: #ffffff;
    font-weight: 600;
    text-align: left;
    padding: 4px 5.5px;
    border-bottom: 1.5px solid #1f3a5f;
  }}
  thead th.num {{
    text-align: right;
  }}
  tbody td {{
    padding: 3.4px 5.5px;
    border-bottom: 0.6px solid #e2e8f0;
    vertical-align: middle;
  }}
  tbody td.num {{
    text-align: right;
    white-space: nowrap;
  }}
  tbody tr:nth-child(even) {{
    background: #f8fafc;
  }}
  tbody tr.highlight {{
    background: #fdf3f0;
    font-weight: 600;
  }}
  tbody tr.highlight td {{
    border-top: 0.8px solid #e5b8ad;
    border-bottom: 0.8px solid #e5b8ad;
    color: #8c2d19;
  }}
  .table-note {{
    font-size: 6.9pt;
    color: #5b6472;
    margin-top: -4px;
    margin-bottom: 8px;
  }}

  /* Page 1 side-by-side figures */
  .fig-grid-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-top: 3px;
  }}
  .fig-card {{
    border: 0.75px solid #dde3ec;
    border-radius: 2px;
    padding: 4.5px 5.5px 5px 5.5px;
    background: #ffffff;
    display: flex;
    flex-direction: column;
  }}
  .fig-card img {{
    width: 100%;
    height: auto;
    display: block;
  }}
  .fig-caption {{
    font-size: 7.05pt;
    line-height: 1.28;
    color: #4b5563;
    margin-top: 3.5px;
    border-top: 0.5px solid #edf0f5;
    padding-top: 3px;
  }}
  .fig-caption strong {{
    color: #1f3a5f;
  }}

  /* Page 2 running header */
  .running-header {{
    display: flex;
    justify-content: space-evenly;
    font-size: 7pt;
    font-weight: 600;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: #5b6472;
    border-bottom: 1.2px solid #1f3a5f;
    padding-bottom: 3px;
    margin-bottom: 7px;
  }}

  /* Bullets for Section 2 */
  .holds-list {{
    list-style: none;
    margin: 0 0 6.5px 0;
  }}
  .holds-list li {{
    position: relative;
    padding-left: 10px;
    margin-bottom: 3.8px;
    font-size: 8.0pt;
    line-height: 1.32;
  }}
  .holds-list li::before {{
    content: "";
    position: absolute;
    left: 0;
    top: 5px;
    width: 4.2px;
    height: 4.2px;
    border-radius: 50%;
    background: #2a9d8f;
  }}
  .holds-list strong {{
    color: #1f3a5f;
  }}

  /* 2x2 critique grid */
  .critique-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5.5px;
    margin-bottom: 6.5px;
  }}
  .crit-card {{
    background: #fafbfd;
    border: 0.7px solid #dde3ec;
    border-top: 2px solid #c8553d;
    padding: 4.5px 6.5px;
    font-size: 7.7pt;
    line-height: 1.3;
  }}
  .crit-card .crit-title {{
    font-weight: 700;
    color: #1f3a5f;
    font-size: 7.95pt;
    margin-bottom: 2px;
  }}
  .crit-card .crit-num {{
    color: #c8553d;
    margin-right: 3px;
  }}

  /* Page 2 stacked wide figure rows with side captions */
  .fig-rows {{
    display: flex;
    flex-direction: column;
    gap: 6px;
    flex: 1;
    justify-content: space-evenly;
    margin-bottom: 5px;
  }}
  .fig-row {{
    display: grid;
    grid-template-columns: 1.72fr 1fr;
    gap: 8px;
    border: 0.75px solid #dde3ec;
    border-radius: 2px;
    padding: 4.5px 6px;
    background: #ffffff;
    align-items: center;
  }}
  .fig-row img {{
    width: 100%;
    max-height: 64mm;
    object-fit: contain;
    display: block;
  }}
  .fig-side {{
    border-left: 0.75px solid #e2e8f0;
    padding-left: 7.5px;
    font-size: 7.35pt;
    line-height: 1.32;
    color: #4b5563;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 4px;
  }}
  .fig-side .fig-title {{
    font-weight: 700;
    color: #1f3a5f;
    font-size: 7.75pt;
    line-height: 1.24;
  }}
  .fig-side .bottom-line {{
    background: #f4f7fa;
    border-left: 2.5px solid #1f3a5f;
    padding: 4px 5.5px;
    font-size: 7.15pt;
    line-height: 1.28;
    color: #1f2937;
    margin-top: 2px;
  }}
  .fig-side .bottom-line strong {{
    color: #1f3a5f;
  }}

  /* Footer */
  .page-footer {{
    margin-top: auto;
    border-top: 0.75px solid #d7dde6;
    padding-top: 4px;
    font-size: 6.8pt;
    line-height: 1.27;
    color: #5b6472;
    display: flex;
    justify-content: space-evenly;
    align-items: flex-end;
    gap: 10px;
  }}
  .page-footer .pg {{
    white-space: nowrap;
    font-weight: 600;
    color: #1f3a5f;
  }}
  code {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 6.95pt;
    background: #f1f5f9;
    padding: 0 2.5px;
    border-radius: 2px;
    color: #1f3a5f;
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1 ==================== -->
<div class="page">
  <div class="top-rule">
    <div class="navy"></div>
    <div class="terra"></div>
  </div>
  <div class="kicker-row">
    <span><span class="tag">Policy Brief</span> &nbsp;&middot;&nbsp; Replication &amp; Methodological Evaluation</span>
    <span>19 December 2026</span>
  </div>

  <h1>Where Does French Public Debt Come From? Replicating and Testing the 2026 <em>Atterrés</em> Audit</h1>
  <div class="subtitle">Empirical verification of Cédric Rogé (<em>Les Économistes Atterrés</em>, Dec. 2026) and the viral Instagram carousel by Clémence Guetté (Dec. 3, 2026)</div>

  <div class="meta-bar">
    <span><strong>Data:</strong> Insee base 2020 (1978–2025 prov.) &middot; DG Trésor / Tableau 11 &middot; Cour des comptes &middot; IMF WEO (Oct. 2026)</span>
    <span class="right"><strong>Repo:</strong> <code>github.com/huguesesc/french-debt</code></span>
  </div>

  <div class="callout">
    <span class="label">Key Takeaway</span>
    Replicating Cédric Rogé's 69-page audit from official Insee base-2020 accounts confirms its historical debt decomposition to the exact decimal (+94.4 pts of GDP from 1980 to 2025) and closely reproduces its counterfactual trajectories. While the underlying arithmetic is sound and <em>Annexe 2</em> is candid about specification choices, the viral social-media summary—attributing 42.5 pts of debt to tax cuts for the wealthy and large firms—drops extreme baseline-date and spending-rule sensitivities, conflates broad household tax cuts with corporate relief, and compares counterfactual French debt against crisis-hit peers.
  </div>

  <h2><span class="sec-num">01</span> From Viral Carousel to Primary Sources</h2>
  <p>
    On 3 December 2026, French MP Clémence Guetté published an Instagram carousel summarizing a 69-page report released two days earlier by Cédric Rogé (Université de Lille / Clersé) for <em>Les Économistes Atterrés</em>: <em>« D’où vient la dette publique ? Un audit de la dette publique de la France »</em>. The carousel distilled the report into a stark claim: France's public debt rose from 21.3% of GDP in 1980 to 115.7% in 2025 not because of runaway public spending, but because of successive crises (~42 pts) and tax cuts for affluent households and large corporations (42.5 pts), without which French debt would sit near 73–74% of GDP.
  </p>
  <p>
    To separate verified accounting from rhetorical simplification, we rebuilt the report's quantitative core directly from Insee annual national accounts (base 2020, tables 1.101–1.103, 3.101, 3.201) and IMF WEO (October 2026). Using the standard debt-dynamics identity &Delta;<em>d<sub>t</sub></em> = <em>d</em><sub><em>t</em>&minus;1</sub>(<em>r<sub>t</sub></em> &minus; <em>g<sub>t</sub></em>)/(1 + <em>g<sub>t</sub></em>) &minus; <em>s</em><sup>prim</sup><sub><em>t</em></sub> + SFA<sub><em>t</em></sub>, every table relying solely on Insee data—Tableaux 5 and 9, linear trend growth (slowing from 2.50% in 1980 to 1.55% in 2025), and all interest-rate scenarios—reproduces Rogé's published figures to the decimal. Over 1980–2025, the +94.4 pt debt surge breaks down into <strong>+61.7 pts</strong> from primary deficits, <strong>+10.9 pts</strong> from the snowball effect, and <strong>+21.8 pts</strong> from stock-flow adjustments (SFA, mostly financial asset acquisitions). Small 0.7–4.0 pt gaps on tax and combined scenarios stem from evenly annualizing Tableau 11 sub-period totals (see methodological note, p. 2).
  </p>

  <table>
    <thead>
      <tr>
        <th style="width:41%;">Indicator / Counterfactual Scenario (2025 S13 Debt, % of GDP)</th>
        <th class="num" style="width:12%;">Replicated</th>
        <th class="num" style="width:12%;">Rogé (2026)</th>
        <th class="num" style="width:19%;">2025 Gap (Ours / Rogé)</th>
        <th style="width:16%;">Carousel Claim</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Observed public debt, 1980 &rarr; 2025 (Central State S13111 = 94.4%)</td>
        <td class="num">21.3 &rarr; 115.7</td>
        <td class="num">21.3 &rarr; 115.7</td>
        <td class="num">&mdash;</td>
        <td>21.3 &rarr; 115.7</td>
      </tr>
      <tr>
        <td>Decomposition 1980–2025: primary / snowball / SFA (Tableau 5)</td>
        <td class="num">+61.7 / +10.9 / +21.8</td>
        <td class="num">identical</td>
        <td class="num">&mdash;</td>
        <td>&mdash;</td>
      </tr>
      <tr>
        <td>Real interest rate = trend growth (symmetric <em>r = g</em>, Tableau 12)</td>
        <td class="num">112.0</td>
        <td class="num">112.0</td>
        <td class="num">&minus;3.7 / &minus;3.7</td>
        <td>&mdash;</td>
      </tr>
      <tr>
        <td>No crises &amp; no emergency support (3-yr spending lag, Tableau 12)</td>
        <td class="num">74.5</td>
        <td class="num">73.8</td>
        <td class="num">&minus;41.2 / &minus;41.9</td>
        <td>&ldquo;~74%&rdquo;</td>
      </tr>
      <tr>
        <td>No net new compulsory-levy measures since 2000 (Tableau 12)</td>
        <td class="num">76.3</td>
        <td class="num">73.2</td>
        <td class="num">&minus;39.4 / &minus;42.5</td>
        <td>&ldquo;42.5 pts&rdquo; (~73%)</td>
      </tr>
      <tr>
        <td>All three factors combined (non-additive, Tableau 12)</td>
        <td class="num">26.8</td>
        <td class="num">22.8</td>
        <td class="num">&minus;88.9 / &minus;92.9</td>
        <td>&mdash;</td>
      </tr>
      <tr class="highlight">
        <td>Sensitivity: No net tax measures since <strong>1990</strong> (Tableau 20)</td>
        <td class="num">147.8</td>
        <td class="num">144.2</td>
        <td class="num">+32.2 / +28.5</td>
        <td>Not mentioned</td>
      </tr>
    </tbody>
  </table>
  <div class="table-note">
    Note: Negative 2025 gaps indicate lower counterfactual debt than observed (115.7% GDP). Crisis-episode breakdown (Tableau 9) also matches to the decimal: 2008–13 (+29.1 pts), 2020 (+16.7 pts), 2021–23 inflation rebound (&minus;5.4 pts), and 2024–25 (+6.2 pts).
  </div>

  <div class="fig-grid-2">
    <div class="fig-card">
      <img src="{fig1}" alt="French Public Debt 1978-2025">
      <div class="fig-caption">
        <strong>Figure 1. Public debt (S13) and central State debt (S13111), 1978–2025.</strong>
        Debt crossed the 60% Maastricht threshold in 1996, then stepped up sharply during the 2008–13 financial crisis (+29.1 pts) and 2020 pandemic (+16.7 pts), reaching 115.7% of GDP in 2025 (prov.).
      </div>
    </div>
    <div class="fig-card">
      <img src="{fig3}" alt="Counterfactual Debt Paths 1980-2025">
      <div class="fig-caption">
        <strong>Figure 2. Counterfactual debt paths, 1980–2025 (Tableau 12 replication).</strong>
        Under Rogé's central assumptions, removing either crises (74.5%) or post-2000 net tax measures (76.3%) cuts 2025 debt by ~40 pts; removing all three factors jointly yields 26.8% (Rogé: 22.8%).
      </div>
    </div>
  </div>

  <div class="page-footer">
    <span>Replication of C. Rogé (2026), <em>D’où vient la dette publique ?</em>, Les Économistes Atterrés (1 Dec. 2026).</span>
    <span class="pg">Page 1 of 2</span>
  </div>
</div>

<!-- ==================== PAGE 2 ==================== -->
<div class="page">
  <div class="running-header">
    <span>French Public Debt Audit: Replication &amp; Methodological Critique</span>
    <span>19 December 2026</span>
  </div>

  <h2><span class="sec-num">02</span> What Holds Up in the Audit</h2>
  <ul class="holds-list">
    <li><strong>Exact accounting and an overlooked stock-flow adjustment:</strong> Insee base-2020 data reproduce Tableaux 5 and 9 identically. Cumulative SFAs (+21.8 pts over 1980–2025, almost entirely pre-2012) are twice the cumulative snowball effect (+10.9 pts), showing that financial asset acquisitions played a major role alongside primary deficits (+61.7 pts).</li>
    <li><strong>A defensible symmetric <em>r = g</em> benchmark:</strong> Unlike the 2014 <em>Atterrés</em> audit—which asymmetrically capped interest rates at growth (<em>r</em> &le; <em>g</em>), inflating the interest-rate effect to &minus;22.1 pts—Rogé applies a symmetric <em>r = g</em> rule that nets the 2015–23 low-rate windfall (&minus;13.4 pts snowball over 2012–25), leaving only <strong>&minus;3.7 pts</strong>. He rightly retires the 2014 "illegitimate interest" thesis—though 2025 marks the snowball's return to positive territory (+0.1 pt).</li>
    <li><strong>A genuine denominator effect on public spending:</strong> Extrapolating non-crisis real GDP growth (1980–2025 OLS trend) puts 2025 output <strong>10.7% below trend</strong>. While ex-interest spending rose from <strong>49.7% to 55.1%</strong> of <em>observed</em> GDP between 2000 and 2025, stripping out Cour des comptes emergency support (€27 bn in 2009–10; €242.9 bn in 2020–24) and scaling by crisis-free trend GDP makes it <em>edge down</em> from <strong>50.9% to 49.2%</strong>. Conditional on accepting the trend-GDP path, headline "spending drift" is largely a denominator and crisis-support effect.</li>
  </ul>

  <h2><span class="sec-num">03</span> What the Carousel Leaves Out: Four Critical Caveats</h2>
  <div class="critique-grid">
    <div class="crit-card">
      <div class="crit-title"><span class="crit-num">1.</span> Start-Date Sensitivity Flips the Sign (~70 pts)</div>
      Moving the tax-measure baseline from 2000 to 1990—adding the 1990–97 hikes (+2.4 pts of GDP)—flips the 2025 effect from <strong>&minus;42.5 pts</strong> to <strong>+28.5 pts</strong> (Rogé) / <strong>+32.2 pts</strong> (ours), lifting counterfactual debt to <strong>144.2%–147.8%</strong>. While 2000 reflects cleaner DG Trésor data, a 10-year window shift reverses the sign: &minus;42.5 pts describes a post-consolidation window, not a structural law.
    </div>
    <div class="crit-card">
      <div class="crit-title"><span class="crit-num">2.</span> Crisis Rule Sensitivity (&minus;18 to &minus;94 pts)</div>
      The headline &minus;41.9 pt crisis effect hinges on an ad-hoc 3-year spending adjustment lag. Under constant GDP shares (immediate adjustment), it shrinks to <strong>&minus;18.2 pts</strong> (&minus;17.1 pts ours); keeping nominal outlays fixed yields <strong>&minus;93.7 pts</strong>. Attributing the full 10.7% output gap to 2008 and 2020 also absorbs pre-2008 demographic and productivity slowdowns into "crisis losses."
    </div>
    <div class="crit-card">
      <div class="crit-title"><span class="crit-num">3.</span> Incidence Distortion (Slide 4)</div>
      Tableau 11 nets <em>all</em> discretionary compulsory-levy measures since 2000 (cuts &minus;7.2 pts, hikes +5.5 pts; net &minus;1.7 pts), including the broad-based abolition of the <em>taxe d'habitation</em> and net of 2010–14 (+3.8 pts) and 2024–25 (+1.0 pt) hikes. Because Tableau 11 does not classify measures by taxpayer incidence, labelling the entire 42.5 pts as "tax cuts for the richest and large corporations" overstates what the series measures.
    </div>
    <div class="crit-card">
      <div class="crit-title"><span class="crit-num">4.</span> Partial Equilibrium &amp; Peer Asymmetry (Slide 6)</div>
      Counterfactuals hold growth, interest rates, and tax bases fixed—ignoring fiscal multipliers (Rogé's Annexe 3 notes tax hikes can <em>raise</em> debt ratios if <em>m</em> &gt; 0.67) and sovereign risk premia. Comparing <em>counterfactual</em> France (~74%) against <em>observed</em> post-crisis peers in IMF WEO data (Slide 6) is asymmetric: all peers absorbed 2008 and 2020, and observed Germany (62.7%) still sits below crisis-free France.
    </div>
  </div>

  <div class="fig-rows">
    <div class="fig-row">
      <img src="{fig4}" alt="Methodological Sensitivity Tornado Chart">
      <div class="fig-side">
        <div class="fig-title">Figure 3. Sensitivity across Tableau 20 specifications (pts of 2025 GDP)</div>
        <div>
          Bars show our replication; black diamonds mark Rogé (2026). Both the crisis spending rule (&minus;17.1 to &minus;93.7 pts) and the tax-measure start year (2000 vs. 1990: &minus;39.4 vs. +32.2 pts) swing 2025 debt impacts by factors of 2–5.
        </div>
        <div class="bottom-line">
          <strong>Bottom line:</strong> Rogé's arithmetic replicates and his <em>Annexe 2</em> is transparent, but the headline ~42 pt magnitudes are assumption-driven; single-figure social-media framing strips away the caveats that govern the sign and scale of the result.
        </div>
      </div>
    </div>

    <div class="fig-row">
      <img src="{fig5}" alt="International Debt Comparison 2025">
      <div class="fig-side">
        <div class="fig-title">Figure 4. 2025 gross public debt across 12 economies (IMF WEO Oct. 2026)</div>
        <div>
          Juxtaposing counterfactual crisis-free (74%) or no-tax-cut (76%) France with observed peer ratios (Germany 62.7%, India 84.3%, Spain 100.5%, UK 102.1%, US 124.4%, Italy 137.1%, Japan 204.8%) compares a shock-free France to crisis-hit peers.
        </div>
      </div>
    </div>
  </div>

  <div class="page-footer">
    <span>
      <strong>Sources &amp; Methodological Note:</strong> Insee annual national accounts, base 2020 (2025 prov.; debt 115.7% vs. IMF WEO Oct. 2026 115.5%); Cour des comptes emergency spending; Rogé (2026), <em>Les Économistes Atterrés</em>. Because <code>tresor.economie.gouv.fr</code> timed out during replication, annual DG Trésor (DT 2025/2) series could not be retrieved; Tableau 11 sub-period totals were evenly annualized (1990–97 shaped via Insee &Delta;TPO), accounting for the &le;3.6 pt gap on tax scenarios. Full code &amp; tables: <code>github.com/huguesesc/french-debt</code>.
    </span>
    <span class="pg">Page 2 of 2</span>
  </div>
</div>

</body>
</html>
"""


def main() -> None:
    html = build_html()
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
        html_path = Path(f.name)

    try:
        cmd = [
            "google-chrome",
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            f"--print-to-pdf={OUT_PDF}",
            "--no-pdf-header-footer",
            f"file://{html_path}",
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    finally:
        html_path.unlink(missing_ok=True)

    info = subprocess.run(["pdfinfo", str(OUT_PDF)], check=True, capture_output=True, text=True).stdout
    print(f"Built {OUT_PDF}")
    for line in info.splitlines():
        if line.startswith(("Pages:", "Page size:", "File size:")):
            print(" ", line)


if __name__ == "__main__":
    main()
