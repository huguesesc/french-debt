"""Harvest an OpenAlex corpus on French public debt (4 themes, 16 queries) -> data/processed/openalex_french_debt_corpus.csv.
Optional env OPENALEX_API_KEY. Run: .venv/bin/python src/openalex_lit_review.py"""
import csv, json, os, re, time, urllib.parse, urllib.request
import pandas as pd

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "openalex_french_debt_corpus.csv")
SELECT = "id,doi,title,authorships,publication_year,primary_location,cited_by_count,abstract_inverted_index,topics,type,open_access"
UA = "french-debt-lit-review/1.0 (academic research; mailto:none@example.org)"
COLS = ["openalex_id", "doi", "title", "authors", "year", "venue", "cited_by_count", "theme", "abstract_snippet", "url"]

QUERIES = {
 "1_debt_dynamics_sustainability": [
  "French public debt sustainability",
  "France fiscal space interest rate growth differential r-g public debt",
  "fiscal multipliers France euro area government spending",
  "public debt decomposition snowball effect stock-flow adjustment France",
 ],
 "2_tax_reforms_fiscal_multipliers": [
  "French tax reform effects wealth tax ISF IFI",
  "France corporate tax cut CICE employment investment",
  "tax cuts fiscal consolidation multipliers France difference-in-differences",
  "wealth tax France capital flight taxpayers response reform",
 ],
 "3_sovereign_spreads_oat_market": [
  "French sovereign bond spread OAT Bund",
  "ECB asset purchase programme PEPP sovereign spreads euro area France",
  "political uncertainty fiscal news sovereign yields France",
  "euro area sovereign bond market investor base France TPI fragmentation",
 ],
 "4_subnational_local_debt": [
  "French municipalities local government debt",
  "France departments regions local public finance",
  "dotation globale de fonctionnement grant cuts French municipalities",
  "French municipalities local taxes elections grants fiscal policy empirical",
 ],
}
# theme relevance: France/euro-area anchor + econ topic field
ANCHOR = re.compile(r"\bfranc(e|ais)\b|french|\boat\b|euro ?(area|zone)|eurozone|\bEMU\b|\becb\b|communes?\b|municipal", re.I)
ECON_FIELD = re.compile(r"economics|econometrics|finance|business|public administration|political science|accounting|management|sociology|geography|law|policy", re.I)
THEME_KW = {
 "1": r"debt|fiscal|deficit|sustainab|multiplier|public finance|government spending|austerity",
 "2": r"\btax|taxation|fiscal|VAT|CICE|payroll|levy|wealth|dividend|revenue",
 "3": r"sovereign|bond|spread|yield|OAT|bund|asset purchase|quantitative easing|\bQE\b|PEPP|risk premi|CDS|debt crisis",
 "4": r"local|municipal|commune|d[ée]partement|region|subnational|sub-national|decentrali|intergovernmental|grant|DGF",
}
VENUE_BAD = re.compile(r"zenodo|research square|scholarworks|country report|oecd economic surveys", re.I)
FR_ONLY = re.compile(r"\bfranc(e|ais)\b|french|communes?\b", re.I)
EXCLUDE = re.compile(r"\b(nuclear|load capacity|patients?|clinical|cancer|bacteri\w*|polymer|battery|neural network|protein)\b|medieval|\b1[0-7]\d\d\b", re.I)

CACHE = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "openalex_cache")

def fetch(q):
    # raw responses cached on disk so filter tweaks cost no API calls
    os.makedirs(CACHE, exist_ok=True)
    cf = os.path.join(CACHE, re.sub(r"\W+", "_", q)[:80] + ".json")
    if os.path.exists(cf): return json.load(open(cf))
    p = {"search": q, "per-page": 50, "select": SELECT}
    if os.environ.get("OPENALEX_API_KEY"): p["api_key"] = os.environ["OPENALEX_API_KEY"]
    req = urllib.request.Request("https://api.openalex.org/works?" + urllib.parse.urlencode(p), headers={"User-Agent": UA})
    for wait in (5, 20, 60, None):
        try:
            with urllib.request.urlopen(req, timeout=60) as r: res = json.load(r)["results"]
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or wait is None: raise
            time.sleep(wait)
    json.dump(res, open(cf, "w"))
    time.sleep(0.25)
    return res

def abstract(inv):
    if not inv: return ""
    w = sorted((i, t) for t, ix in inv.items() for i in ix)
    return re.sub(r"\s+", " ", " ".join(t for _, t in w)).strip()

def ok(w, text, theme="", venue=""):
    if (w.get("publication_year") or 0) < 1990 or VENUE_BAD.search(venue) or not re.search(THEME_KW[theme[0]], text, re.I): return False
    if not w.get("title") or w.get("type") not in ("article", "preprint", "book", "book-chapter", "report", "dissertation", None): return False
    if EXCLUDE.search(text) or not (FR_ONLY if theme[0] in "24" else ANCHOR).search(text): return False
    return any(ECON_FIELD.search((t.get("field") or {}).get("display_name", "")) or ECON_FIELD.search((t.get("subfield") or {}).get("display_name", "")) for t in (w.get("topics") or [])[:3])

def main():
    rows, seen_id, seen_doi = [], set(), set()
    for theme, qs in QUERIES.items():
        for q in qs:
            res = fetch(q); kept = 0
            for w in res:
                doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", (w.get("doi") or "")).lower()
                ab = abstract(w.get("abstract_inverted_index"))
                if w["id"] in seen_id or (doi and doi in seen_doi) or not ok(w, f"{w.get('title')} {ab}", theme, ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""): continue
                seen_id.add(w["id"]); doi and seen_doi.add(doi); kept += 1
                loc = w.get("primary_location") or {}
                rows.append(dict(openalex_id=w["id"], doi=doi, title=re.sub(r"\s+", " ", w["title"]).strip(),
                    authors="; ".join(a["author"]["display_name"] for a in w.get("authorships", [])[:6]) + (" et al." if len(w.get("authorships", [])) > 6 else ""),
                    year=w.get("publication_year"), venue=((loc.get("source") or {}).get("display_name") or ""),
                    cited_by_count=w.get("cited_by_count", 0), theme=theme, abstract_snippet=ab[:450],
                    url=f"https://doi.org/{doi}" if doi else w["id"]))
            print(f"[{theme}] {q!r}: {len(res)} fetched, {kept} kept")
    df = pd.DataFrame(rows, columns=COLS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    df.to_csv(OUT, index=False, quoting=csv.QUOTE_NONNUMERIC)
    print(f"\nTotal {len(df)} papers -> {OUT}")
    for th, g in df.groupby("theme"):
        print(f"\n== {th}: n={len(g)}, median cites={g.cited_by_count.median():.0f}, max={g.cited_by_count.max()}, years {g.year.min()}-{g.year.max()}")
        for _, r in g.nlargest(5, "cited_by_count").iterrows(): print(f"   {r.cited_by_count:>5} {r.year} {r.title[:90]}")

if __name__ == "__main__": main()
