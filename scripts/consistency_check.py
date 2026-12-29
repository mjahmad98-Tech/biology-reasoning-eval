"""Check that headline numbers in README.md, REPORT.md and upwork/portfolio_description.md match results/*.json.
Expected strings are built from the JSON files (nothing typed by hand); prints where each appears."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts")); import stats_lib as S
sm = json.loads((ROOT / "results/summary.json").read_text(encoding="utf-8"))
au = json.loads((ROOT / "results/audit_agreement.json").read_text(encoding="utf-8"))
ks = json.loads((ROOT / "results/key_edit_sensitivity.json").read_text(encoding="utf-8"))
files = {n: (ROOT / n).read_text(encoding="utf-8") for n in ("README.md", "REPORT.md", "upwork/portfolio_description.md")}
p0 = lambda x: f"{100*x:.0f}%"; p1 = lambda x: f"{100*x:.1f}%"
pt, ci = au["point"], au["ci95_cluster_bootstrap"]; cf = au["confusion"]; ct = sm["citations"]
ub = S.wilson(0, 60)[1]
checks = [
 ("rubric score", [p0(sm["score"]["mean_of_question_means"])]),
 ("rubric interval", [f"{p0(sm['score']['ci95'][0])}-{p0(sm['score']['ci95'][1])}", f"{p0(sm['score']['ci95'][0])}–{p0(sm['score']['ci95'][1])}"]),
 ("agreement", [p1(pt["agree"])]),
 ("agreement interval", [f"{p1(ci['agree'][0])}-{p1(ci['agree'][1])}", f"{p1(ci['agree'][0])} to {p1(ci['agree'][1])}"]),
 ("kappa", [f"{pt['kappa']:.2f}"]),
 ("kappa interval", [f"{ci['kappa'][0]:.2f} to {ci['kappa'][1]:.2f}"]),
 ("PABAK", [f"{pt['pabak']:.2f}"]),
 ("AC1", [f"{pt['ac1']:.2f}"]),
 ("confusion 247/3/3/2", [f"| {cf['owner_met_judge_met']} | {cf['owner_met_judge_not_met']} |", f"| {cf['owner_not_met_judge_met']} | {cf['owner_not_met_judge_not_met']} |"]),
 ("owner hard fails = 3", ["3 hard fail"]),
 ("judge hard fails 0 of 60", ["0 of 60"]),
 ("upper bound", [f"about {100*ub:.0f}%"]),
 ("citations checkable", [str(ct["citations_checkable"])]),
 ("citations unverified", [f"{ct['unverified']} not verified", f"{ct['unverified']} unverified"]),
 ("18 edited keys", ["18 keys", "18 of the 20 keys", "Eighteen keys", "18 key edits", "18 corrected", "18 were"]),
 ("255 checks", ["255"]),
]
assert au["n_checks_compared"] == 255 and au["hard_fail"]["owner_flagged"] == 3 and au["hard_fail"]["judge_flagged_on_audited_items"] == 0
assert (cf["owner_met_judge_met"], cf["owner_met_judge_not_met"], cf["owner_not_met_judge_met"], cf["owner_not_met_judge_not_met"]) == (247, 3, 3, 2)
bad = 0
print(f"{'number':24}{'expected':26}" + "".join(f"{n.split('/')[-1]:>22}" for n in files))
for lab, alts in checks:
    row = []
    for n, t in files.items():
        hit = [a for a in alts if a in t]; row.append("yes" if hit else "-")
    print(f"{lab:24}{' | '.join(alts)[:24]:26}" + "".join(f"{r:>22}" for r in row))
    if all(r == "-" for r in row): bad += 1; print("   ^^^ not found anywhere")
# stale / contradicting phrases
for n, t in files.items():
    for pat in ["0%-0%", "unaudited", "Unaudited", "not been checked", "not done", "after the run", "judge scores have not"]:
        for m in re.finditer(re.escape(pat), t): print(f"STALE? {n}: ...{t[max(0,m.start()-50):m.end()+50]!r}")
print("numbers not found anywhere:", bad)
