"""Create the BLANK owner audit: audit/judge_audit.csv (60 part-answers) and the hidden judge values.

Stratified, seeded draw: 3 distinct parts per question, each from a random one of that question's 3
Setup A runs = 60 items, shuffled. The audit file contains no judge score and no key text. The owner
reads the private key, and for each item writes which of the listed check ids the answer met, and
any hard-fail ids. Nothing in the owner columns is ever filled by anyone but the owner.

The judge's values for the same items go to audit/judge_values_for_audit.csv. Do not open that file
before finishing the audit: it is the thing being checked.
"""
import csv, hashlib, json, random, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import judge as J


def split_parts(text):
    pos = [(m.start(), int(m.group(1))) for m in re.finditer(r"(?im)^\W*(?:#+\s*)?\**\s*Part\s+([1-6])\b", text)]
    out = {}
    for i, (s, n) in enumerate(pos):
        e = pos[i + 1][0] if i + 1 < len(pos) else len(text)
        out.setdefault(n, text[s:e].strip())
    return out


def part_check_ids(q):
    t = J.key_parts(q)
    d = {}
    for cid, part in re.findall(r"^\| (\d+\.\d+) \| (\d)[a-e]? \|", t, flags=re.M):
        d.setdefault(int(part), []).append(cid)
    return d


def main():
    seed = int(J.seed()[:12], 16)
    rng = random.Random(seed)
    cmap = json.loads(J.MAP.read_text(encoding="utf-8"))
    by = {(m["question"], m["run"], m["repeat"], m["kind"]): i for i, m in cmap.items()}
    items = []
    for n in range(1, 21):
        q = f"Q{n:02d}"
        ids = part_check_ids(q)
        for part in rng.sample(sorted(ids), 3):
            run = rng.choice([1, 2, 3])
            d = json.loads((ROOT / "runs" / "setup_a" / f"{q}_run{run}.json").read_text(encoding="utf-8"))
            txt = split_parts(d["response"]).get(part)
            if not txt:
                continue
            items.append((q, run, part, txt, ids[part]))
    rng.shuffle(items)
    with open(ROOT / "audit" / "judge_audit.csv", "w", newline="", encoding="utf-8") as f, \
         open(ROOT / "audit" / "judge_values_for_audit.csv", "w", newline="", encoding="utf-8") as g:
        w = csv.writer(f); v = csv.writer(g)
        w.writerow(["audit_id", "question", "part", "check_ids_for_this_part", "answer_part_text",
                    "OWNER_check_ids_met (fill in)", "OWNER_hard_fail_ids (fill in)", "OWNER_notes"])
        v.writerow(["audit_id", "judge_item", "judge_check_ids_met_in_this_part", "judge_check_ids_not_met_in_this_part"])
        for k, (q, run, part, txt, cids) in enumerate(items, 1):
            aid = f"A{k:02d}"
            w.writerow([aid, q, part, " ".join(cids), txt, "", "", ""])
            sc = json.loads((ROOT / "judge" / "scores" / f"{by[(q, run, 0, 'model')]}.json").read_text(encoding="utf-8"))["result"]["checks"]
            met = {c["id"]: c["met"] for c in sc}
            v.writerow([aid, by[(q, run, 0, "model")], " ".join(c for c in cids if met[c]), " ".join(c for c in cids if not met[c])])
    print(len(items), "items written; owner columns blank")


if __name__ == "__main__":
    main()
