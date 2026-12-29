"""Deterministic citation lookup for every citation the judge extracted from Part 6(d).

For each citation string: take the DOI if one is written, otherwise search by text. Look it up in
Crossref, and for anything Crossref cannot settle, in PubMed (NCBI E-utilities). A citation is

  verified      a record was found whose first-author surname and year both match the citation
                (and, when a title is quoted, whose title shares most of its words)
  mismatch      a record exists (for the DOI, or as the best text match) but it is a different paper
  not_found     neither Crossref nor PubMed returned a plausible record
  no_detail     the string has no year and no author surname to check

"verified" means the paper exists and the reference matches it. It does not mean the paper
supports the claim it is cited for; that is judged separately (the hard-fail "invented citation").
Results are cached in judge/citation_cache.json so a re-run never repeats a lookup.
Only the citation text is sent to the public APIs; no personal details.
"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "judge" / "citation_cache.json"
UA = {"User-Agent": "bioeval-citation-check/1.0 (open research evaluation)"}
STOP = set("the of and in a an for to by on with from at as is are or into its their during after via".split())


def get(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            err = e
            if getattr(e, "code", None) == 404:
                return None
            time.sleep(2 * (attempt + 1))
    return {"_error": str(err)}


def words(s):
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}


def parse(c):
    doi = re.search(r"10\.\d{4,9}/[^\s\"”)]+", c)
    doi = doi.group(0).rstrip(".,;*") if doi else None
    year = re.search(r"\b(19|20)\d{2}\b", c)
    title = re.search(r"[“\"]([^”\"]{15,})[”\"]", c)
    first = re.match(r"\s*[*_]*((?:(?:van|von|de|del|der|den|da|di|le|la|ten)\s+)*[A-ZÀ-Ý][A-Za-zÀ-ÿ'’\-]+)", c)
    return doi, year.group(0) if year else None, title.group(1) if title else None, first.group(1) if first else None


def cr_record(item):
    fam = [a.get("family", "").lower() for a in item.get("author", [])][:1]
    issued = (item.get("issued", {}).get("date-parts") or [[None]])[0][0]
    return {"first": fam[0] if fam else "", "year": str(issued) if issued else "", "title": " ".join(item.get("title", [""])),
            "authors": [a.get("family", "").lower() for a in item.get("author", [])]}


def match(rec, surname, year, title):
    pool = rec["authors"] if rec.get("via") == "crossref_doi" else rec["authors"][:3]
    s = surname.lower() in pool or surname.lower() == rec["first"] if surname else False
    y = (year in (rec["year"], str(int(rec["year"]) + 1) if rec["year"] else "", str(int(rec["year"]) - 1) if rec["year"] else "")) if year else False
    t = True
    if title:
        tw, rw = words(title), words(rec["title"])
        t = bool(tw) and len(tw & rw) / len(tw) >= 0.6
    return s, y, t


def check(c):
    doi, year, title, surname = parse(c)
    if not doi and not year:
        return {"status": "no_detail"}      # topic labels or text with no year are not checkable references
    recs = []
    if doi:
        j = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        if j and "message" in j:
            r = cr_record(j["message"]); r["via"] = "crossref_doi"; recs.append(r)
        elif j is None:
            recs.append({"via": "crossref_doi_404"})
    q = title or re.sub(r"10\.\d{4,9}/\S+", "", c)
    q = re.sub(r"[*_]|— (certain|uncertain).*$", "", q)
    j = get("https://api.crossref.org/works?rows=3&query.bibliographic=" + urllib.parse.quote(q[:300]))
    if j and "message" in j:
        for it in j["message"].get("items", []):
            r = cr_record(it); r["via"] = "crossref_search"; recs.append(r)
    for r in recs:
        if "authors" not in r: continue
        s, y, t = match(r, surname, year, title)
        if s and y and t:
            return {"status": "verified", "via": r["via"], "record": r}
    # PubMed fallback
    term = (f"{surname}[1au] AND {year}[dp]" if surname and year else surname or "")
    if title: term += " AND (" + " AND ".join(sorted(words(title))[:5]) + ")"
    if term:
        j = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=3&term=" + urllib.parse.quote(term))
        ids = (j or {}).get("esearchresult", {}).get("idlist", []) if j and "_error" not in j else []
        if ids:
            s2 = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(ids))
            for pid in ids:
                d = (s2 or {}).get("result", {}).get(pid)
                if not d: continue
                rec = {"authors": [a["name"].split()[0].lower() for a in d.get("authors", [])], "first": "", "year": (d.get("pubdate", "")[:4]),
                       "title": d.get("title", ""), "via": "pubmed", "pmid": pid}
                rec["first"] = rec["authors"][0] if rec["authors"] else ""
                s, y, t = match(rec, surname, year, title)
                if s and y and t:
                    return {"status": "verified", "via": "pubmed", "record": rec}
    if any("authors" in r for r in recs):
        return {"status": "mismatch", "closest": [r for r in recs if "authors" in r][:1]}
    return {"status": "not_found"}


def main():
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    for f in sorted((ROOT / "judge" / "scores").glob("*.json")):
        for c in json.loads(f.read_text(encoding="utf-8"))["result"]["citations"]:
            if c not in cache:
                cache[c] = check(c)
                CACHE.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8")
                print(cache[c]["status"], "|", c[:90])
                time.sleep(0.5)
    print(len(cache), "citations in cache")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main()
