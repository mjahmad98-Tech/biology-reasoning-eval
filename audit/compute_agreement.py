"""Owner-versus-judge agreement on the 60 audited part-answers.

Inputs (read-only): audit/judge_audit_with_checks_completed.csv (the owner's file, never edited),
audit/judge_values_for_audit.csv and judge/scores/*.json (the judge's values).
Owner convention: space-separated IDs; NONE; "?" = unclear (the owner used none).
Writes results/audit_agreement.json and results/audit_hard_fail_disagreements.md.
Unit: each check ID listed for the audited part (owner-met vs judge-met), clustered by question.
"""
import csv, json, re, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import stats_lib as S

REPS, SEED = 10000, S.SEED


def load():
    owner = list(csv.DictReader(open(ROOT / "audit" / "judge_audit_with_checks_completed.csv", newline="", encoding="utf-8-sig")))
    jv = {r["audit_id"]: r for r in csv.DictReader(open(ROOT / "audit" / "judge_values_for_audit.csv", newline="", encoding="utf-8"))}
    return owner, jv


def parse_cell(cell):
    cell = cell.strip()
    if cell.upper() == "NONE": return set(), set()
    toks = cell.split()
    return {t.rstrip("?") for t in toks if not t.endswith("?")}, {t.rstrip("?") for t in toks if t.endswith("?")}


def metrics(o, j):
    o, j = np.asarray(o, bool), np.asarray(j, bool)
    po = float(np.mean(o == j))
    pe_k = o.mean() * j.mean() + (1 - o.mean()) * (1 - j.mean())
    kappa = float("nan") if pe_k == 1 else (po - pe_k) / (1 - pe_k)
    pi = (o.mean() + j.mean()) / 2
    pe_g = 2 * pi * (1 - pi)
    ac1 = float("nan") if pe_g == 1 else (po - pe_g) / (1 - pe_g)
    return {"agree": po, "kappa": kappa, "pabak": 2 * po - 1, "ac1": ac1}


def main():
    owner, jv = load()
    rows = []                                 # (question, check_id, owner_met, judge_met, audit_id)
    unclear = 0
    for r in owner:
        ids = r["check_ids_for_this_part"].split()
        met, unc = parse_cell(r["OWNER_check_ids_met (fill in)"])
        assert not (met | unc) - set(ids), (r["audit_id"], (met | unc) - set(ids))
        unclear += len(unc)
        jmet = set(jv[r["audit_id"]]["judge_check_ids_met_in_this_part"].split())
        jnot = set(jv[r["audit_id"]]["judge_check_ids_not_met_in_this_part"].split())
        assert jmet | jnot == set(ids)
        for i in ids:
            if i in unc: continue
            rows.append((r["question"], i, i in met, i in jmet, r["audit_id"]))
    o = np.array([x[2] for x in rows]); j = np.array([x[3] for x in rows])
    qs = sorted({x[0] for x in rows}); qidx = {q: np.array([k for k, x in enumerate(rows) if x[0] == q]) for q in qs}
    point = metrics(o, j)
    rng = np.random.default_rng(SEED); boots = {k: [] for k in point}
    for _ in range(REPS):
        pick = rng.integers(0, len(qs), len(qs))
        idx = np.concatenate([qidx[qs[p]] for p in pick])
        m = metrics(o[idx], j[idx])
        for k, v in m.items():
            if not np.isnan(v): boots[k].append(v)
    ci = {k: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] for k, v in boots.items()}
    nboot_kappa = len(boots["kappa"])
    tab = {"owner_met_judge_met": int(np.sum(o & j)), "owner_met_judge_not_met": int(np.sum(o & ~j)),
           "owner_not_met_judge_met": int(np.sum(~o & j)), "owner_not_met_judge_not_met": int(np.sum(~o & ~j))}
    dis = [{"audit_id": x[4], "question": x[0], "check": x[1], "owner_met": bool(x[2]), "judge_met": bool(x[3])} for x in rows if x[2] != x[3]]
    # hard fails: item level = (audit row, hard-fail id of that question)
    hf_items = []; hf_dis = []
    for r in owner:
        defs = dict(re.findall(r"^(\d+\.H\d): (.*)$", r["hard_fail_definitions"], flags=re.M))
        owner_hf, owner_unc = parse_cell(r["OWNER_hard_fail_ids (fill in)"])
        item = jv[r["audit_id"]]["judge_item"]
        js = json.loads((ROOT / "judge" / "scores" / f"{item}.json").read_text(encoding="utf-8"))["result"]["hard_fails"]
        jmap = {h["id"]: h for h in js}
        for hid, wording in defs.items():
            ov, jvv = hid in owner_hf, bool(jmap[hid]["triggered"])
            hf_items.append((ov, jvv))
            if ov != jvv:
                hf_dis.append({"audit_id": r["audit_id"], "question": r["question"], "part": r["part"], "hard_fail": hid, "wording": wording,
                               "owner_flagged": ov, "judge_triggered": jvv, "owner_note": r["OWNER_notes"], "judge_evidence": jmap[hid]["evidence"],
                               "judge_all_hard_fails_for_this_answer": [h["id"] for h in js if h["triggered"]]})
    wl, wu = S.wilson(0, 60)
    out = {"n_rows": len(owner), "n_checks_compared": len(rows), "n_unclear_excluded": unclear, "cluster": "question (20 clusters, bootstrap resamples questions)",
           "reps": REPS, "seed": SEED, "point": point, "ci95_cluster_bootstrap": ci, "bootstrap_reps_with_defined_kappa": nboot_kappa,
           "confusion": tab, "owner_met_rate": float(o.mean()), "judge_met_rate": float(j.mean()),
           "check_disagreements": dis, "hard_fail": {"items_compared": len(hf_items), "owner_flagged": sum(a for a, _ in hf_items),
           "judge_flagged_on_audited_items": sum(b for _, b in hf_items), "disagreements": len(hf_dis),
           "judge_zero_of_60_wilson95": [wl, wu]}}
    (ROOT / "results" / "audit_agreement.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    md = ["# Hard-fail disagreements: owner versus judge (shown side by side; no ruling is made)\n"]
    for d in hf_dis:
        md += [f"## {d['audit_id']} - {d['question']} part {d['part']} - {d['hard_fail']}\n", f"- **Hard-fail wording (key):** {d['wording']}",
               f"- **Owner:** flagged. Note: {d['owner_note']}", f"- **Judge:** {'triggered' if d['judge_triggered'] else 'not triggered'}. Judge's evidence field: {d['judge_evidence'] or '(empty)'}",
               f"- Hard fails the judge flagged anywhere on this answer: {d['judge_all_hard_fails_for_this_answer'] or 'none'}\n"]
    (ROOT / "results" / "audit_hard_fail_disagreements.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("n_checks_compared", "n_unclear_excluded", "point", "ci95_cluster_bootstrap", "bootstrap_reps_with_defined_kappa", "confusion", "owner_met_rate", "judge_met_rate")}, indent=1))
    print("check disagreements:", len(dis)); print("hard fail:", json.dumps(out["hard_fail"], default=str)[:400])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main()
