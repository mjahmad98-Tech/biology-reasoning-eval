"""Search the PMC open-access subset for candidate papers.

Usage: python -I scripts/find_candidates.py "<pmc query>" [retmax]

Prints PMCID, year, journal, licence URL and title for each hit, so a candidate
can be screened before its full text is read.
"""
import sys
import time
import json
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TOOL = "&tool=biology-reasoning-eval"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "biology-reasoning-eval/0.1"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main(query, retmax=25):
    url = (BASE + "esearch.fcgi?db=pmc&retmax=%d&retmode=json&sort=pub_date&term=%s%s"
           % (int(retmax), urllib.parse.quote(query), TOOL))
    ids = json.loads(get(url))["esearchresult"].get("idlist", [])
    if not ids:
        print("no hits")
        return
    time.sleep(0.4)
    raw = get(BASE + "efetch.fcgi?db=pmc&retmode=xml&id=" + ",".join(ids) + TOOL)
    root = ET.fromstring(raw)
    for art in root.iter("article"):
        def first(path):
            el = art.find(path)
            return " ".join("".join(el.itertext()).split()) if el is not None else ""
        pmcid = doi = ""
        for aid in art.iter("article-id"):
            kind = aid.get("pub-id-type") or ""
            val = (aid.text or "").strip()
            if kind in ("pmc", "pmcid") and not pmcid:
                pmcid = val if val.upper().startswith("PMC") else "PMC" + val
            elif kind == "doi" and not doi:
                doi = val
        lic = art.find(".//permissions/license")
        lic_url = lic.get("{http://www.w3.org/1999/xlink}href") if lic is not None else ""
        if not lic_url and lic is not None:
            for u in lic.iter("ext-link"):
                lic_url = u.get("{http://www.w3.org/1999/xlink}href") or ""
                break
        body = art.find("body")
        nsec = len(list(body.iter("sec"))) if body is not None else 0
        print(f"{pmcid}\t{first('.//article-meta//pub-date/year')}\t"
              f"{first('.//journal-title')[:40]}\tlic={lic_url}\tsecs={nsec}\tdoi={doi}\n"
              f"   {first('.//article-meta//article-title')}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 25)
