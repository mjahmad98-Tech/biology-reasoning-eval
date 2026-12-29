"""Does the headline score depend on the keys that were edited after sealing (Amendment 8)?
Recomputes the Setup A score (mean of question means, 95% bootstrap over questions) three ways:
all checks; without check 9.9 (the one reworded check); and without the four questions whose keys
had a substantive edit beyond the hard-fail clarification (Q02, Q05, Q06, Q09). Read-only."""
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import stats_lib as S

cmap = json.loads((ROOT / "judge" / "item_map.json").read_text(encoding="utf-8"))
by = {}
for f in (ROOT / "judge" / "scores").glob("*.json"):
    d = json.loads(f.read_text(encoding="utf-8")); m = cmap[d["item"]]
    if m["kind"] == "model" and m["repeat"] == 0:
        by.setdefault(m["question"], []).append({c["id"]: c["met"] for c in d["result"]["checks"]})


def score(excl_checks=(), excl_q=()):
    qm = []
    for q, runs in sorted(by.items()):
        if q in excl_q: continue
        qm.append(np.mean([np.mean([v for k, v in r.items() if k not in excl_checks]) for r in runs]))
    qm = np.array(qm); return float(qm.mean()), S.boot_ci(qm), len(qm)


out = {"all_checks": score(), "without_check_9.9": score(excl_checks={"9.9"}), "without_Q02_Q05_Q06_Q09": score(excl_q={"Q02", "Q05", "Q06", "Q09"})}
(ROOT / "results" / "key_edit_sensitivity.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
for k, (m, ci, n) in out.items(): print(f"{k}: {100*m:.1f}% ({100*ci[0]:.1f}-{100*ci[1]:.1f}), {n} questions")
