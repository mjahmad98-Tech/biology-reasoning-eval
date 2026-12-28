"""Fail if any question file shares a run of N or more consecutive words with a
saved paper full text.

Usage: python -I scripts/check_overlap.py [N]   (default N = 12)

Words are lowercased and stripped of punctuation before comparison, so a match
is about wording rather than formatting. Numbers, gene names and assay names are
expected to recur; what must not recur is a long span of the paper's prose.
"""
import pathlib
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = pathlib.Path(__file__).resolve().parent.parent
FT = ROOT / "papers" / "fulltext"
QDIR = ROOT / "questions"

WORD = re.compile(r"[a-z0-9]+")


def words(text):
    return WORD.findall(text.lower())


def shingles(ws, n):
    return {" ".join(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def main(n=12):
    texts = sorted(FT.glob("*.txt"))
    if not texts:
        print("no saved full texts in papers/fulltext/ -- run fetch_fulltext.py first")
        return 1
    paper_shingles = {}
    for p in texts:
        paper_shingles[p.stem] = shingles(words(p.read_text(encoding="utf-8")), n)

    failures = 0
    checked = 0
    for q in sorted(QDIR.glob("Q*.md")):
        qs = shingles(words(q.read_text(encoding="utf-8")), n)
        checked += 1
        for stem, ps in paper_shingles.items():
            common = qs & ps
            if common:
                failures += 1
                print(f"FAIL {q.name} shares {len(common)} {n}-word span(s) with {stem}:")
                for c in sorted(common)[:5]:
                    print(f"    \"{c}\"")
    if failures:
        print(f"\n{failures} overlap failure(s) across {checked} question file(s)")
        return 1
    print(f"no {n}-word overlap: {checked} question file(s) vs {len(texts)} paper full text(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 12))
