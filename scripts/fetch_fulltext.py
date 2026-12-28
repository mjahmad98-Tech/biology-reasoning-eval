"""Fetch PMC full-text XML for a list of PMCIDs and save to papers/fulltext/.

Usage: python -I scripts/fetch_fulltext.py PMC11176084 PMC11078181 ...

Writes <PMCID>.xml (raw) and <PMCID>.txt (plain text of body sections) and
prints one line per paper: PMCID, whether a <body> was returned, licence text,
title, journal, year, and the section headings found.
"""
import re
import sys
import time
import pathlib
import urllib.request
import xml.etree.ElementTree as ET

EFETCH = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
          "?db=pmc&id={pmcid}&rettype=xml&retmode=xml&tool=biology-reasoning-eval")
OUT = pathlib.Path(__file__).resolve().parent.parent / "papers" / "fulltext"


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def text_of(el):
    return " ".join("".join(el.itertext()).split())


def main(pmcids):
    OUT.mkdir(parents=True, exist_ok=True)
    for pmcid in pmcids:
        num = pmcid.replace("PMC", "")
        raw_path = OUT / f"PMC{num}.xml"
        if not raw_path.exists():
            req = urllib.request.Request(
                EFETCH.format(pmcid=num),
                headers={"User-Agent": "biology-reasoning-eval/0.1"},
            )
            with urllib.request.urlopen(req, timeout=120) as r:
                raw = r.read()
            raw_path.write_bytes(raw)
            time.sleep(0.5)
        raw = raw_path.read_bytes()
        root = ET.fromstring(raw)
        art = root.find(".//article")
        if art is None:
            print(f"PMC{num}\tNO-ARTICLE")
            continue
        title_el = art.find(".//article-meta//article-title")
        title = text_of(title_el) if title_el is not None else "?"
        jrn_el = art.find(".//journal-title")
        jrn = text_of(jrn_el) if jrn_el is not None else "?"
        yr_el = art.find(".//article-meta//pub-date/year")
        yr = yr_el.text if yr_el is not None else "?"
        lic = art.find(".//permissions/license")
        lic_txt = ""
        if lic is not None:
            lic_txt = (lic.get("{http://www.w3.org/1999/xlink}href") or "") + " " + text_of(lic)
            lic_txt = re.sub(r"\s+", " ", lic_txt)[:160]
        body = art.find("body")
        heads = []
        plain = []
        if body is not None:
            for sec in body.iter("sec"):
                t = sec.find("title")
                if t is not None:
                    heads.append(text_of(t))
            plain.append(text_of(body))
        # figure/table captions carry the panel-level numbers
        caps = []
        for fw in art.iter():
            if fw.tag in ("fig", "table-wrap"):
                lab = fw.find("label")
                cap = fw.find("caption")
                caps.append((text_of(lab) if lab is not None else "") + ": " +
                            (text_of(cap) if cap is not None else ""))
        (OUT / f"PMC{num}.txt").write_text(
            f"TITLE: {title}\nJOURNAL: {jrn}\nYEAR: {yr}\nLICENSE: {lic_txt}\n\n"
            + "\n\n".join(plain) + "\n\n=== FIGURE/TABLE CAPTIONS ===\n"
            + "\n\n".join(caps),
            encoding="utf-8",
        )
        print(f"PMC{num}\tbody={'yes' if body is not None else 'NO'}\t"
              f"chars={len(plain[0]) if plain else 0}\tlic={lic_txt!r}\n"
              f"  {jrn} {yr} :: {title}\n  secs: {heads[:14]}")


if __name__ == "__main__":
    main(sys.argv[1:])
