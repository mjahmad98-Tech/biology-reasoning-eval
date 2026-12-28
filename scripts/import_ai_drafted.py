#!/usr/bin/env python3
"""Split an AI-drafted, owner-adopted answer file into answers/ai_drafted_owner_adopted/.

The answer text is copied unchanged. Only the header is replaced, because the
source file's header claimed question hashes that do not match the committed
question files. Correct hashes are computed here from questions/Qxx.md.
Also runs the 12-word overlap test of every answer against the saved full texts.

    python -I scripts/import_ai_drafted.py <path-to-source.md>
"""
import hashlib
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
OUT = REPO / "answers" / "ai_drafted_owner_adopted"
TOK = re.compile(r"[a-z0-9]+")


def sha(b: bytes) -> str:
    return hashlib.sha256(b.replace(b"\r\n", b"\n")).hexdigest()


def shingles(text, n=12):
    w = TOK.findall(text.lower())
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def main(src):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raw = pathlib.Path(src).read_bytes()
    text = raw.decode("utf-8")
    parts = re.split(r"^# Owner answer — (Q\d\d)\s*$", text, flags=re.M)
    papers = {p.name: shingles(p.read_text(encoding="utf-8", errors="replace"))
              for p in (REPO / "papers" / "fulltext").glob("*.txt")}
    OUT.mkdir(parents=True, exist_ok=True)
    bad = 0
    for q, body in zip(parts[1::2], parts[2::2]):
        target = OUT / f"{q}.md"
        if target.exists():
            raise SystemExit(f"refusing to overwrite {target.name}")
        # keep everything from the first Part heading onward, unchanged
        i = body.index("## Part 1")
        answer = body[i:].rstrip() + "\n"
        # drop the trailing '---' separator the combined file puts between questions
        answer = re.sub(r"\n---\s*$", "\n", answer)
        qhash = sha((REPO / "questions" / f"{q}.md").read_bytes())
        header = (
            f"# AI-drafted, owner-adopted answer — {q}\n\n"
            "Set: AI-DRAFTED, OWNER-ADOPTED ARM. This is **not** a blind human answer and is\n"
            "never pooled with answers/owner/.\n"
            f"Question: questions/{q}.md\n"
            f"Question file SHA-256 (computed at import): {qhash}\n"
            "Drafted by: an AI model, in a conversation outside this repository (per the\n"
            "source file's own header). Which model and which prompt are not recorded.\n"
            "Adopted by: the owner, who reviewed these answers and states on 2026-12-29 that\n"
            "he stands behind them as his position (self-reported; see analysis_plan.md,\n"
            "Amendments 4 and 5). Edits made during review are not recorded.\n"
            "Key seen before drafting: not known; the drafting conversation is outside this\n"
            "repository. The owner reports not having opened the key.\n"
            "Answer text below is copied unchanged from the source file.\n\n"
        )
        target.write_text(header + answer, encoding="utf-8", newline="\n")
        hit = [(name, len(shingles(answer) & sh)) for name, sh in papers.items()]
        hit = [h for h in hit if h[1]]
        if hit:
            bad += 1
            print(f"{q}: 12-word overlap with {hit}")
    print(f"wrote {len(parts[1::2])} files; source sha256 {sha(raw)}; overlap failures: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
