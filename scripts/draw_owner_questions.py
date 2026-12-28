#!/usr/bin/env python3
"""Draw the 10 of 20 questions the owner answers blind.

The seed is not chosen by anyone: it is the SHA-256 of the committed
key_hashes.txt (line endings normalised). Questions are ranked by
SHA-256(seed + ":" + qid) and the first 10 are the owner-blind set; the other
10 are the set whose key the owner adjudicates. This ranking uses only hashlib,
so it gives the same answer on any Python version or platform.

Writes draw_record.json and blank answer templates in answers/owner/. It will
never overwrite an existing answer file.
"""
import hashlib
import json
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
N_QUESTIONS = 20
N_BLIND = 10


def qids():
    return [f"Q{i:02d}" for i in range(1, N_QUESTIONS + 1)]


def seed_from(hash_text: bytes) -> str:
    return hashlib.sha256(hash_text.replace(b"\r\n", b"\n")).hexdigest()


def draw(seed_hex: str, ids=None, n_blind: int = N_BLIND):
    ids = list(ids or qids())
    ranked = sorted(ids, key=lambda q: hashlib.sha256(f"{seed_hex}:{q}".encode()).hexdigest())
    return sorted(ranked[:n_blind]), sorted(ranked[n_blind:])


def parts_of(question_md: str):
    return re.findall(r"^### (Part \d+ — .+)$", question_md, re.M)


def template(qid: str, qhash: str, parts, secondary: bool = False) -> str:
    body = "\n\n".join(f"## {p}\n\n" for p in parts)
    tag = (
        "Set: SECONDARY (not in the pre-registered draw; analysed as exploratory)\n"
        if secondary else
        "Set: PRIMARY (drawn by the pre-registered seeded draw)\n"
    )
    return (
        f"# Owner answer — {qid}\n\n"
        f"{tag}"
        f"Question: questions/{qid}.md\n"
        f"Question file SHA-256 at draw: {qhash}\n\n"
        "Status: NOT YET ANSWERED\n"
        "Date started:\n"
        "Date finished:\n"
        "Sources used beyond the data card (list them, or write \"none\"):\n"
        "I have not opened the key files or seen any reference answer for this question (confirm when you answer):\n\n"
        "Answer in your own words, from your own knowledge. Do not use an AI model.\n"
        "If a part cannot be settled from the data card, say so rather than guessing.\n\n"
        f"{body}\n"
    )


def make_secondary():
    """Blank templates for the 10 questions not in the primary draw.

    Reads draw_record.json (never modifies it) and never overwrites a file.
    Added by the dated amendment in analysis_plan.md.
    """
    record = json.loads((REPO / "draw_record.json").read_text(encoding="utf-8"))
    out_dir = REPO / "answers" / "owner"
    made = []
    for q in record["owner_adjudicates_key"]:
        target = out_dir / f"{q}.md"
        if target.exists():
            print(f"refusing to overwrite {target.name}")
            return 1
        text = (REPO / "questions" / f"{q}.md").read_text(encoding="utf-8")
        qhash = hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()
        target.write_text(template(q, qhash, parts_of(text), secondary=True),
                          encoding="utf-8", newline="\n")
        made.append(q)
    print("secondary templates:", " ".join(made))
    return 0


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if "--secondary" in sys.argv[1:]:
        return make_secondary()
    hash_file = REPO / "key_hashes.txt"
    if not hash_file.exists():
        print("key_hashes.txt not found: run seal_keys.py and commit it first")
        return 1
    record_path = REPO / "draw_record.json"
    if record_path.exists():
        print("draw_record.json already exists; the draw is made once")
        return 1
    seed = seed_from(hash_file.read_bytes())
    blind, adjudicate = draw(seed)
    areas = {}
    import csv
    for r in csv.DictReader(open(REPO / "papers.csv", encoding="utf-8")):
        areas[r["id"]] = r["area"]
    counts = {}
    for q in blind:
        counts[areas[q]] = counts.get(areas[q], 0) + 1
    out_dir = REPO / "answers" / "owner"
    out_dir.mkdir(parents=True, exist_ok=True)
    for q in blind:
        target = out_dir / f"{q}.md"
        if target.exists():
            print(f"refusing to overwrite {target.name}")
            return 1
        text = (REPO / "questions" / f"{q}.md").read_text(encoding="utf-8")
        qhash = hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()
        target.write_text(template(q, qhash, parts_of(text)), encoding="utf-8", newline="\n")
    record = {
        "method": "rank by sha256(seed + ':' + qid); first 10 are owner-blind",
        "seed_source": "sha256 of key_hashes.txt, line endings normalised to LF",
        "seed": seed,
        "owner_blind": blind,
        "owner_adjudicates_key": adjudicate,
        "owner_blind_by_area": counts,
    }
    record_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("owner answers blind :", " ".join(blind))
    print("owner adjudicates   :", " ".join(adjudicate))
    print("blind set by area   :", counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
