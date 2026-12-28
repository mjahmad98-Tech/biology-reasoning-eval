"""Write a readable Results-plus-captions dump for one paper.

Usage: python -I scripts/dump_results.py PMC13443452 <outfile>

Only the Results section and the figure/table captions are written, because
those are what a Data card is built from. Methods and Discussion are skipped.
"""
import pathlib
import re
import sys
import textwrap
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
FT = ROOT / "papers" / "fulltext"


def flat(el):
    return " ".join("".join(el.itertext()).split()) if el is not None else ""


def wrap(s, indent=""):
    return "\n".join(textwrap.wrap(s, 100, initial_indent=indent,
                                   subsequent_indent=indent)) or indent


def main(pmcid, out):
    art = ET.fromstring((FT / f"{pmcid}.xml").read_bytes()).find(".//article")
    body = art.find("body")
    lines = [f"### {pmcid} :: {flat(art.find('.//article-title'))}", ""]

    def emit_sec(sec, depth=1):
        t = sec.find("title")
        name = flat(t)
        lines.append("")
        lines.append(("#" * (depth + 2)) + " " + name)
        for child in sec:
            if child.tag == "p":
                lines.append(wrap(flat(child)))
            elif child.tag == "sec":
                emit_sec(child, depth + 1)

    top = [s for s in body.findall("sec")] if body is not None else []
    wanted = [s for s in top if re.match(r"^\s*results?\b", flat(s.find("title")), re.I)]
    if not wanted:
        # some journals run an unlabelled narrative; fall back to everything
        # that is not Methods, Discussion or Introduction
        skip = re.compile(r"^\s*(methods?|materials|discussion|introduction|main)\b", re.I)
        wanted = [s for s in top if not skip.match(flat(s.find("title")))]
    for s in wanted:
        emit_sec(s)

    lines += ["", "", "=" * 80, "FIGURE AND TABLE CAPTIONS", "=" * 80]
    for fw in art.iter():
        if fw.tag in ("fig", "table-wrap"):
            lines.append("")
            lines.append("--- " + flat(fw.find("label")))
            lines.append(wrap(flat(fw.find("caption"))))

    pathlib.Path(out).write_text("\n".join(lines), encoding="utf-8")
    print(f"{out}: {sum(len(x) for x in lines)} chars")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
