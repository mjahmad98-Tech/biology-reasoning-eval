"""Build papers.csv from the saved PMC XML plus a hand-kept area/note mapping.

Every bibliographic field is read out of the saved article XML, so nothing in
papers.csv is written from memory. Run after scripts/fetch_fulltext.py.

Usage: python -I scripts/make_papers_csv.py
"""
import csv
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = pathlib.Path(__file__).resolve().parent.parent
FT = ROOT / "papers" / "fulltext"
SEL = ROOT / "papers" / "selection.json"
XLINK = "{http://www.w3.org/1999/xlink}href"


def flat(el):
    return " ".join("".join(el.itertext()).split()) if el is not None else ""


def licence_of(art):
    lic = art.find(".//permissions/license")
    if lic is None:
        return "not stated in PMC XML"
    url = lic.get(XLINK) or ""
    if not url:
        for u in lic.iter("ext-link"):
            url = u.get(XLINK) or ""
            if url:
                break
    txt = flat(lic)
    if "creativecommons.org/licenses/" in url:
        code = url.split("licenses/")[1].strip("/").upper().replace("/", " ")
        return f"CC {code} ({url})"
    if url:
        return f"{url}"
    return re.sub(r"\s+", " ", txt)[:120]


def record(pmcid):
    art = ET.fromstring((FT / f"{pmcid}.xml").read_bytes()).find(".//article")
    # only the main article's own front matter: sub-articles (eLife reviews,
    # peer-review blocks) carry their own DOIs and must not be picked up
    ids = {}
    for a in art.findall("./front/article-meta/article-id"):
        ids.setdefault(a.get("pub-id-type"), (a.text or "").strip())
    authors = []
    for c in art.findall(".//article-meta//contrib"):
        if c.get("contrib-type") not in (None, "author"):
            continue
        sn, gn = c.find(".//surname"), c.find(".//given-names")
        if sn is not None:
            authors.append(f"{flat(sn)} {flat(gn)}".strip())
    # earliest pub-date year on record
    years = [int(y.text) for y in art.findall(".//article-meta//pub-date/year") if (y.text or "").isdigit()]
    vol = flat(art.find(".//article-meta/volume"))
    issue = flat(art.find(".//article-meta/issue"))
    fp, lp = flat(art.find(".//article-meta/fpage")), flat(art.find(".//article-meta/lpage"))
    elo = flat(art.find(".//article-meta/elocation-id"))
    pages = (f"{fp}-{lp}" if fp and lp else fp) or elo
    body = art.find("body")
    res_heads = []
    if body is not None:
        for sec in body.iter("sec"):
            t = sec.find("title")
            if t is None:
                continue
            name = flat(t)
            if re.match(r"^(results?|RESULTS?)\b", name, re.I):
                for sub in sec.iter("sec"):
                    st = sub.find("title")
                    if st is not None and sub is not sec:
                        res_heads.append(flat(st))
    nfig = len([f for f in art.iter("fig")])
    ntab = len([t for t in art.iter("table-wrap")])
    return {
        "authors": authors,
        "journal": flat(art.find(".//journal-title")),
        "year": min(years) if years else "",
        "volume": vol, "issue": issue, "pages": pages,
        "doi": ids.get("doi", ""), "pmid": ids.get("pmid", ""),
        "pmcid": pmcid,
        "licence": licence_of(art),
        "n_fig": nfig, "n_tab": ntab,
        "results_heads": res_heads,
        "body_chars": len(flat(body)) if body is not None else 0,
    }


def main():
    sel = json.loads(SEL.read_text(encoding="utf-8"))
    rows = []
    for entry in sel:
        r = record(entry["pmcid"])
        a = r["authors"]
        cite_authors = (a[0] + " et al." if len(a) > 2 else "; ".join(a)) if a else "?"
        rows.append({
            "id": entry["id"],
            "area": entry["area"],
            "authors": cite_authors,
            "n_authors": len(a),
            "journal": r["journal"],
            "year": r["year"],
            "volume_issue_pages": f"{r['volume']}({r['issue']}):{r['pages']}".replace("():", ":"),
            "doi": r["doi"],
            "pmid": r["pmid"],
            "pmcid": r["pmcid"],
            "licence": r["licence"],
            "fulltext_path": f"papers/fulltext/{r['pmcid']}.xml (+ .txt)",
            "body_chars": r["body_chars"],
            "n_display_items": r["n_fig"] + r["n_tab"],
            "results_sections": " | ".join(r["results_heads"]),
            "results_contains": entry["results_contains"],
            "verification_note": entry["verification_note"],
        })
    out = ROOT / "papers.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {out} ({len(rows)} rows)")
    for r in rows:
        print(f"{r['id']}\t{r['area']}\t{r['authors']}\t{r['journal']} {r['year']}\t{r['licence'][:40]}")


if __name__ == "__main__":
    main()
