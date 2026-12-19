"""Build the non-economist 2-page A4 explainer PDF: output/report_french_debt_plain.pdf."""
from __future__ import annotations

import base64
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "output" / "figures"
OUT_PDF = ROOT / "output" / "report_french_debt_plain.pdf"


def img_data_uri(filename: str) -> str:
    data = (FIG_DIR / filename).read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:image/png;base64,{b64}"


def build_html() -> str:
    fig3 = img_data_uri("fig3_scenarios_contrefactuels_1980_2025.png")
    fig4 = img_data_uri("fig4_sensibilite_methodologique.png")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Fact-Checking the Viral French Debt Post</title>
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
    color: #24303f;
    font-family: 'IBM Plex Sans', 'Inter', sans-serif;
    font-size: 10.5pt;
    line-height: 1.5;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  .page {{
    width: 210mm;
    height: 297mm;
    padding: 15mm 19mm 14mm 19mm;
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
    flex-shrink: 0;
    height: 3.5px;
    margin-bottom: 10px;
  }}
  .top-rule .navy {{
    flex: 1;
    background: #1b365d;
  }}
  .top-rule .terra {{
    width: 36mm;
    background: #c0563c;
  }}

  .kicker {{
    font-size: 8pt;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #6b7280;
    margin-bottom: 7px;
  }}
  .kicker .accent {{
    color: #c0563c;
  }}

  h1 {{
    font-family: 'IBM Plex Serif', Georgia, serif;
    font-size: 20.5pt;
    font-weight: 700;
    line-height: 1.18;
    color: #1b365d;
    margin-bottom: 9px;
    letter-spacing: -0.01em;
  }}

  .lead {{
    font-size: 10.6pt;
    line-height: 1.5;
    color: #374151;
    margin-bottom: 14px;
  }}

  /* Big-number stat strip */
  .stat-strip {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 11px;
    margin-bottom: 16px;
  }}

  .stat-card {{
    background: #f7f8fa;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #1b365d;
    border-radius: 4px;
    padding: 10px 12px 9px 12px;
  }}
  .stat-card.teal {{
    border-top-color: #2b8a78;
  }}
  .stat-card.terra {{
    border-top-color: #c0563c;
  }}

  .stat-num {{
    font-family: 'IBM Plex Serif', Georgia, serif;
    font-size: 17pt;
    font-weight: 700;
    line-height: 1.15;
    color: #1b365d;
    margin-bottom: 4px;
  }}
  .stat-card.teal .stat-num {{
    color: #236f61;
  }}
  .stat-card.terra .stat-num {{
    color: #b5482f;
  }}

  .stat-label {{
    font-size: 8.8pt;
    font-weight: 600;
    color: #1f2937;
    margin-bottom: 2px;
  }}

  .stat-sub {{
    font-size: 8.1pt;
    line-height: 1.35;
    color: #5b6472;
  }}

  /* Section headings */
  h2 {{
    font-family: 'IBM Plex Serif', Georgia, serif;
    font-size: 13.5pt;
    font-weight: 700;
    color: #1b365d;
    margin-bottom: 9px;
    padding-bottom: 4px;
    border-bottom: 1.2px solid #e5e7eb;
  }}

  p {{
    margin-bottom: 9px;
  }}

  /* Figure container */
  .figure-box {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 5px;
    padding: 10px 12px 9px 12px;
    margin-top: 6px;
  }}

  .figure-title {{
    font-size: 9.6pt;
    font-weight: 700;
    color: #1b365d;
    margin-bottom: 3px;
  }}

  .figure-guide {{
    font-size: 8.8pt;
    line-height: 1.4;
    color: #4b5563;
    margin-bottom: 7px;
  }}

  .figure-box img {{
    display: block;
    width: 100%;
    height: auto;
  }}

  /* Page 2 running header */
  .running-header {{
    display: flex;
    flex-shrink: 0;
    justify-content: space-between;
    align-items: center;
    font-size: 7.8pt;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #6b7280;
    border-bottom: 1px solid #e5e7eb;
    padding-bottom: 6px;
    margin-bottom: 13px;
  }}

  /* Numbered caveats list */
  .caveats {{
    display: flex;
    flex-direction: column;
    gap: 10px;
    margin-bottom: 12px;
  }}

  .caveat-item {{
    display: grid;
    grid-template-columns: 24px 1fr;
    gap: 10px;
    align-items: start;
  }}

  .caveat-num {{
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: #1b365d;
    color: #ffffff;
    font-size: 9.5pt;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: 2px;
  }}

  .caveat-text {{
    font-size: 10.2pt;
    line-height: 1.47;
    color: #24303f;
  }}

  .caveat-text strong {{
    color: #111827;
  }}

  /* Bottom line callout */
  .bottom-line {{
    background: #f8f5f2;
    border-left: 4px solid #c0563c;
    border-radius: 0 5px 5px 0;
    padding: 10px 14px;
    margin-top: 12px;
  }}

  .bottom-line-title {{
    font-size: 8.6pt;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #b5482f;
    margin-bottom: 4px;
  }}

  .bottom-line p {{
    font-size: 9.9pt;
    line-height: 1.47;
    color: #24303f;
    margin-bottom: 0;
  }}

  /* Page footer */
  .page-footer {{
    margin-top: auto;
    padding-top: 8px;
    border-top: 0.8px solid #d9e0e8;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 12px;
    font-size: 7.7pt;
    line-height: 1.38;
    color: #6b7280;
  }}

  .page-footer code {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 7.3pt;
    color: #374151;
  }}

  .page-footer .pg {{
    white-space: nowrap;
    font-weight: 600;
    color: #4b5563;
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

  <div class="kicker">
    <span class="accent">Explainer Brief</span> &nbsp;&middot;&nbsp; French Public Debt &nbsp;&middot;&nbsp; December 2026
  </div>

  <h1>Fact-Checking the Viral French Debt Post:<br>What the Numbers Really Say</h1>

  <p class="lead">
    On December 3, 2026, French MP Clémence Guetté posted a viral Instagram carousel arguing that France’s rising public debt isn’t due to overspending — blaming 42 points on the 2008 and Covid crises and another 42 points on “tax cuts for the richest households and big corporations.” Those numbers come from a real December 2026 report by University of Lille economist Cédric Rogé for <em>Les Économistes Atterrés</em>, which we independently checked against official French (INSEE) and IMF statistics.
  </p>

  <div class="stat-strip">
    <div class="stat-card">
      <div class="stat-num">21% &rarr; 116%</div>
      <div class="stat-label">France’s debt since 1980</div>
      <div class="stat-sub">Public debt as a share of annual economic output (2025).</div>
    </div>
    <div class="stat-card teal">
      <div class="stat-num">&minus;42 pts</div>
      <div class="stat-label">Attributed to 2008 &amp; Covid</div>
      <div class="stat-sub">Lost economic growth plus emergency crisis support.</div>
    </div>
    <div class="stat-card terra">
      <div class="stat-num">&minus;42 pts</div>
      <div class="stat-label">Attributed to tax cuts</div>
      <div class="stat-sub">Net tax changes since 2000 — putting debt near 74%.</div>
    </div>
  </div>

  <h2>What holds up</h2>

  <p>
    <strong>The basic math checks out against official data.</strong> When we rebuilt the report’s calculations from France’s national statistics agency (INSEE), the core figures lined up closely. Public spending did not suddenly run wild: when the economy shrinks or slows after a major crisis, government spending looks bigger as a share of the economy even if the government didn’t go on a spending spree.
  </p>

  <p>
    <strong>Crises and low interest rates tell a real part of the story.</strong> The 2008 financial crash and Covid left France’s economy roughly 11% smaller than its earlier growth trend, while temporary emergency aid added a one-off jump. Meanwhile, over a decade of unusually low interest rates meant borrowing costs explain less than 4 points of the rise since 1980.
  </p>

  <div class="figure-box">
    <div class="figure-title">Chart 1. France’s actual debt vs. the report’s “what-if” scenarios (1980–2025)</div>
    <div class="figure-guide">
      The dark blue line shows France’s real debt climbing to 116% of GDP; removing either the 2008/Covid crises (teal) or net tax cuts since 2000 (red) lowers it to roughly 74–76%, while removing interest-rate swings alone (yellow) barely moves the 2025 total.
    </div>
    <img src="{fig3}" alt="Counterfactual debt paths 1980-2025">
  </div>

  <div class="page-footer">
    <span>Independent replication of Cédric Rogé (2026), <em>D’où vient la dette publique ?</em>, using official INSEE (base 2020) and IMF data.</span>
    <span class="pg">Page 1 of 2</span>
  </div>
</div>

<!-- ==================== PAGE 2 ==================== -->
<div class="page">
  <div class="running-header">
    <span>Fact-Checking the Viral French Debt Post</span>
    <span>The Missing Context</span>
  </div>

  <h2>The four big caveats the post leaves out</h2>

  <div class="caveats">
    <div class="caveat-item">
      <div class="caveat-num">1</div>
      <div class="caveat-text">
        <strong>The starting year does all the heavy lifting.</strong> Pick a different starting year, and the answer flips upside down. Counting tax changes from <strong>2000</strong> gives the headline &minus;42 points — but starting just ten years earlier in <strong>1990</strong> (which includes the 1990s tax hikes) reverses the result completely, leaving debt <em>higher</em> at around <strong>144% of GDP</strong> (+28 points).
      </div>
    </div>

    <div class="caveat-item">
      <div class="caveat-num">2</div>
      <div class="caveat-text">
        <strong>The crisis number depends heavily on guesswork.</strong> How much debt you blame on 2008 and Covid hinges on what you assume government spending would have done without them. Depending on that single rule, the crisis share swings anywhere from <strong>18 points to 94 points</strong>; the headline 42 sits in the middle only because the study assumes a three-year delay before spending adjusts.
      </div>
    </div>

    <div class="caveat-item">
      <div class="caveat-num">3</div>
      <div class="caveat-text">
        <strong>Not all tax cuts went to the rich and big corporations.</strong> The post labels the entire 42 points as giveaways to wealthy households and large firms. In reality, the study counts <em>every</em> net tax change since 2000 — including broad middle-class cuts like scrapping the local housing tax (<em>taxe d’habitation</em>), partly offset by tax hikes in 2010–2014 and 2024–2025.
      </div>
    </div>

    <div class="caveat-item">
      <div class="caveat-num">4</div>
      <div class="caveat-text">
        <strong>An unfair country comparison — and static math.</strong> Saying France at a hypothetical 74% would beat Italy, the UK, Canada, or the US compares a <em>what-if</em> France against <em>real-world</em> countries that also took 2008 and Covid hits (and ignores Germany at 63%). The math also assumes keeping taxes higher would have had zero drag on hiring, investment, or growth.
      </div>
    </div>
  </div>

  <div class="figure-box">
    <div class="figure-title">Chart 2. Change one assumption, and the numbers swing wildly</div>
    <div class="figure-guide">
      Each bar shows how much lower (left) or higher (right) France’s 2025 debt would be under different assumptions; notice how moving the tax starting year from 2000 to 1990 flips the red bar from about &minus;40 points to +30 points.
    </div>
    <img src="{fig4}" alt="Sensitivity of 2025 debt results to assumptions">
  </div>

  <div class="bottom-line">
    <div class="bottom-line-title">Bottom Line</div>
    <p>
      The viral post gets one important point right: France’s debt rise isn’t a simple story of runaway spending, and the underlying report matches official INSEE data. But turning a sensitive “what-if” exercise into two neat 42-point soundbites hides the study’s own caveat — shift the starting year or a single spending rule, and the headline numbers swing dramatically or even flip sign.
    </p>
  </div>

  <div class="page-footer">
    <span>
      <strong>Sources:</strong> INSEE annual national accounts (2025 provisional); IMF <em>World Economic Outlook</em> (Oct. 2026); Cédric Rogé (2026), <em>Les Économistes Atterrés</em>. Replication code &amp; data: <code>github.com/huguesesc/french-debt</code>.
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
