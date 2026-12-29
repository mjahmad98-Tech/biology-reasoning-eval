"""Add the key's exact check and hard-fail wording to the blank owner audit.

Reads audit/judge_audit.csv (unchanged) and the private keys (the version after the logged key edits,
the one the judge saw), writes audit/judge_audit_with_checks.csv with two extra columns. No judge
verdict, score or value is read or written here.
"""
import csv, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import judge as J


def tables(q):
    t = J.key_parts(q)
    checks = {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| (\d+\.\d+) \| [^|]*\| (.*?) \| [^|]*\|$", t, flags=re.M)}
    hard = {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| (\d+\.H\d) \| [^|]*\| (.*?) \| [^|]*\|$", t, flags=re.M)}
    return checks, hard


def main():
    src = ROOT / "audit" / "judge_audit.csv"
    out = ROOT / "audit" / "judge_audit_with_checks.csv"
    cache = {}
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head, body = rows[0], rows[1:]
    qi, ci = head.index("question"), head.index("check_ids_for_this_part")
    new = [head + ["check_text", "hard_fail_definitions"]]
    for r in body:
        q = r[qi]
        if q not in cache:
            cache[q] = tables(q)
        checks, hard = cache[q]
        ids = r[ci].split()
        missing = [i for i in ids if i not in checks]
        assert not missing, (q, missing)
        new.append(r + ["\n".join(f"{i}: {checks[i]}" for i in ids), "\n".join(f"{i}: {h}" for i, h in hard.items())])
    with open(out, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(new)
    print(len(body), "rows written to", out)


if __name__ == "__main__":
    main()
