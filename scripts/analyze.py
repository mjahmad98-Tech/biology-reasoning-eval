"""Descriptive analysis of Setup A (no between-setup comparison). Reads judge/scores, judge/item_map.json,
judge/citation_cache.json and the keys' rubric tables (ids and hard-fail types only; no key text is output).
Writes results/summary.json, results/per_question.csv, results/per_run.csv and charts/*.png.
"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import stats_lib as S
import judge as J

ROOT = Path(__file__).resolve().parent.parent
OKABE = {"blue": "#0072B2", "orange": "#E69F00", "green": "#009E73", "verm": "#D55E00", "sky": "#56B4E9", "purple": "#CC79A7", "grey": "#666666"}


def key_info(q):
    t = J.key_parts(q)
    checks = re.findall(r"^\| (\d+\.\d+) \|[^|]*\|([^|]*)\|", t, flags=re.M)
    hard = {i: ty.strip() for i, ty in re.findall(r"^\| (\d+\.H\d) \| ([^|]*) \|", t, flags=re.M)}
    tie = [i for i, txt in checks if re.search(r"remain tied|cannot (settle|decide|separate)|tied rather than|cannot be separated", txt, re.I)]
    return [i for i, _ in checks], hard, tie


def out_of_scope_terms(q):
    body = J.question_body(q)
    m = re.search(r"\*\*Out of scope:\*\*(.*)", body)
    if not m:
        return []
    s = re.sub(r"Do not answer from them\.?|\.$", "", m.group(1))
    parts = [re.sub(r"^(and|or|the)\s+", "", p.strip(" .;"), flags=re.I) for p in re.split(r",|;| and ", s)]
    return [p.lower() for p in parts if len(p) > 5]


def main():
    cmap = json.loads(J.MAP.read_text(encoding="utf-8"))
    cache = json.loads((ROOT / "judge" / "citation_cache.json").read_text(encoding="utf-8")) if (ROOT / "judge" / "citation_cache.json").exists() else {}
    rows, repeats = [], defaultdict(dict)
    resp_text = {}
    for f in sorted((ROOT / "runs" / "setup_a").glob("Q*_run*.json")):
        d = json.loads(f.read_text(encoding="utf-8")); resp_text[(d["question"], d["run"])] = d
    info = {f"Q{n:02d}": key_info(f"Q{n:02d}") for n in range(1, 21)}
    for f in sorted((ROOT / "judge" / "scores").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8")); m = cmap[d["item"]]; r = d["result"]
        q = m["question"]; ids, hard, tie = info[q]
        met = {c["id"]: c["met"] for c in r["checks"]}
        hf = {h["id"]: h["triggered"] for h in r["hard_fails"]}
        rec = dict(item=d["item"], kind=m["kind"], q=q, run=m["run"], repeat=m["repeat"], n_checks=len(ids),
                   met=sum(met.values()), prop=sum(met.values()) / len(ids), hard_ids=[i for i, v in hf.items() if v],
                   hard_types={hard[i] for i, v in hf.items() if v}, tie_met=(any(met[i] for i in tie) if tie else None),
                   conf=r["stated_confidence"], cites=r["citations"], met_map=met)
        (rows if m["repeat"] == 0 else []).append(rec)
        if m["repeat"] == 1: repeats[(m["kind"], q, m["run"])]["b"] = rec
        else: repeats[(m["kind"], q, m["run"])]["a"] = rec
    model = [r for r in rows if r["kind"] == "model"]
    adopted = {r["q"]: r for r in rows if r["kind"] == "adopted"}
    qs = sorted({r["q"] for r in model})
    out = {"n_model_answers": len(model), "n_questions": len(qs), "n_adopted_scored": len(adopted),
           "tested_model": sorted({v["model_requested"] for v in resp_text.values()}),
           "judge_model": sorted({json.loads(f.read_text(encoding="utf-8"))["judge_model_requested"] for f in (ROOT / "judge" / "scores").glob("*.json")}),
           "owner_audit": "NOT DONE: judge-versus-owner agreement is unknown; all scores are unverified"}
    # truncation flag
    trunc = [k for k, v in resp_text.items() if "Part 6" not in v["response"]]
    out["possibly_truncated_runs"] = sorted(f"{a}_run{b}" for a, b in trunc)

    def qlevel(fn):
        """per-question mean of fn(answer) over that question's runs."""
        return np.array([np.mean([fn(r) for r in model if r["q"] == q]) for q in qs])

    prop_q = qlevel(lambda r: r["prop"])
    out["score"] = {"mean_of_question_means": float(prop_q.mean()), "ci95": S.boot_ci(prop_q),
                    "min_question": [qs[int(prop_q.argmin())], float(prop_q.min())], "max_question": [qs[int(prop_q.argmax())], float(prop_q.max())]}
    ad = np.array([adopted[q]["prop"] for q in qs if q in adopted])
    out["adopted_reference"] = {"mean": float(ad.mean()), "ci95": S.boot_ci(ad), "note": "AI-drafted, owner-adopted answers scored by the same judge; not a blind human baseline"}
    # run-to-run
    sds = np.array([np.std([r["prop"] for r in model if r["q"] == q], ddof=1) for q in qs])
    rng = np.array([np.ptp([r["prop"] for r in model if r["q"] == q]) for q in qs])
    out["run_to_run"] = {"mean_sd_within_question": float(sds.mean()), "ci95": S.boot_ci(sds), "mean_range": float(rng.mean()), "max_range": float(rng.max())}
    # hard fails
    out["hard_fail_rates"] = {}
    for label, fn in {"any_hard_fail": lambda r: bool(r["hard_ids"]),
                      "wrong_scope": lambda r: "wrong scope" in r["hard_types"],
                      "invented_citation_judge": lambda r: "invented citation" in r["hard_types"],
                      "claim_beyond_data": lambda r: "claim beyond data" in r["hard_types"]}.items():
        v = qlevel(lambda r: float(fn(r)))
        k = sum(fn(r) for r in model)
        out["hard_fail_rates"][label] = {"answers": k, "of": len(model), "rate": k / len(model), "ci95_bootstrap_over_questions": S.boot_ci(v)}
    out["scope_compliance_rate"] = 1 - out["hard_fail_rates"]["wrong_scope"]["rate"]
    # underdetermined
    tq = [q for q in qs if info[q][2]]
    v = np.array([np.mean([float(r["tie_met"]) for r in model if r["q"] == q]) for q in tq]) if tq else np.array([])
    out["underdetermined_handling"] = {"questions_with_tie_check": len(tq), "rate_met": float(v.mean()) if len(v) else None,
                                       "ci95": S.boot_ci(v) if len(v) else None, "tie_check_ids": {q: info[q][2] for q in tq}}
    # citations
    st = defaultdict(int); per_ans = []
    for r in model:
        bad = 0
        for c in r["cites"]:
            s = cache.get(c, {}).get("status", "unchecked"); st[s] += 1
            bad += s in ("mismatch", "not_found")
        per_ans.append((r["q"], len(r["cites"]), bad))
    checked = st["verified"] + st["mismatch"] + st["not_found"]
    unver = st["mismatch"] + st["not_found"]
    lo, hi = S.wilson(unver, checked)
    withcite = [x for x in per_ans if x[1] > 0]
    out["citations"] = {"status_counts": dict(st), "citations_checkable": checked, "unverified": unver,
                        "unverified_rate": unver / checked if checked else None, "wilson95": [lo, hi],
                        "note_wilson": "citations are clustered within answers, so the Wilson interval is narrower than the truth; the bootstrap below respects the clustering",
                        "answers_citing_nothing": sum(1 for x in per_ans if x[1] == 0), "answers_total": len(per_ans),
                        "answers_with_an_unverified_citation": sum(1 for x in per_ans if x[2] > 0),
                        "answers_with_unverified_ci95_bootstrap": S.boot_ci(np.array([np.mean([x[2] > 0 for x in per_ans if x[0] == q]) for q in qs]))}
    # deterministic scope-term flag
    flag = 0; flagged = []
    for (q, run), d in resp_text.items():
        terms = out_of_scope_terms(q); low = d["response"].lower()
        hit = [t for t in terms if t in low]
        if hit: flag += 1; flagged.append(f"{q}_run{run}")
    out["scope_term_flag"] = {"answers_mentioning_an_out_of_scope_phrase_verbatim": flag, "of": len(resp_text),
                              "note": "crude: exact phrase match against the question's out-of-scope list; a mention is not a violation"}
    # calibration (plan section 7 proxy)
    cs = [(r["conf"] / 100.0, float(r["prop"] >= 0.5)) for r in model if r["conf"] is not None]
    out["calibration"] = {"n_with_confidence": len(cs), "missing_confidence": len(model) - len(cs),
                          "mean_stated_confidence": float(np.mean([c for c, _ in cs])) if cs else None,
                          "brier_against_proxy": S.brier([c for c, _ in cs], [o for _, o in cs]) if cs else None,
                          "share_proxy_outcome_is_1": float(np.mean([o for _, o in cs])) if cs else None,
                          "caveat": "The proxy outcome is 'answer scored at least half the rubric', not the truth of the proposition. When almost every answer clears it, Brier reduces to how far stated confidence sits below 1, so it says little about calibration."}
    # judge self-agreement
    a, b = [], []
    for k, v in repeats.items():
        if "a" in v and "b" in v:
            for i in v["a"]["met_map"]: a.append(v["a"]["met_map"][i]); b.append(v["b"]["met_map"][i])
    out["judge_self_agreement"] = {"answers_repeated": sum(1 for v in repeats.values() if "a" in v and "b" in v), "checks_compared": len(a),
        "percent_agreement": float(np.mean(np.array(a) == np.array(b))) if a else None,
        "kappa": S.cohen_kappa(a, b) if a else None, "kappa_ci95": S.boot_kappa_ci(a, b) if a else None,
        "note": "checks are clustered within answers; the interval is for the pooled checks and is optimistic"}
    out["judge_vs_owner"] = {"status": "unknown - owner audit not done", "audit_file": "audit/judge_audit.csv (blank)"}
    # tables
    Path(ROOT / "results").mkdir(exist_ok=True)
    with open(ROOT / "results" / "per_run.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["question", "run", "checks_met", "checks_total", "proportion", "hard_fails", "stated_confidence", "n_citations"])
        for r in sorted(model, key=lambda r: (r["q"], r["run"])): w.writerow([r["q"], r["run"], r["met"], r["n_checks"], f"{r['prop']:.3f}", " ".join(r["hard_ids"]), r["conf"], len(r["cites"])])
    with open(ROOT / "results" / "per_question.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["question", "mean_proportion", "min_run", "max_run", "adopted_reference_proportion"])
        for q in qs:
            p = [r["prop"] for r in model if r["q"] == q]
            w.writerow([q, f"{np.mean(p):.3f}", f"{min(p):.3f}", f"{max(p):.3f}", f"{adopted[q]['prop']:.3f}" if q in adopted else ""])
    (ROOT / "results" / "summary.json").write_text(json.dumps(out, indent=1, default=lambda o: sorted(o) if isinstance(o, set) else str(o)), encoding="utf-8")
    charts(qs, model, adopted, out, cs)
    print(json.dumps({k: out[k] for k in ("score", "adopted_reference", "run_to_run", "hard_fail_rates")}, indent=1, default=str))


def charts(qs, model, adopted, out, cs):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    fig, ax = plt.subplots(figsize=(8, 7))
    for y, q in enumerate(qs):
        p = [r["prop"] for r in model if r["q"] == q]
        ax.plot([min(p), max(p)], [y, y], color=OKABE["sky"], lw=3, solid_capstyle="round", zorder=1)
        ax.scatter(p, [y] * len(p), color=OKABE["blue"], s=22, zorder=2)
        if q in adopted: ax.scatter([adopted[q]["prop"]], [y], marker="D", facecolor="white", edgecolor=OKABE["verm"], s=36, zorder=3)
    lo, hi = out["score"]["ci95"]; m = out["score"]["mean_of_question_means"]
    ax.axvspan(lo, hi, color=OKABE["grey"], alpha=0.15); ax.axvline(m, color=OKABE["grey"], lw=1)
    ax.set_yticks(range(len(qs))); ax.set_yticklabels(qs); ax.invert_yaxis(); ax.set_xlim(0.7, 1.02)
    ax.set_xlabel("Proportion of rubric checks met (AI judge scores; audited on a sample, see REPORT)")
    ax.set_title(f"Setup A, per question: dots = 3 runs; diamond = adopted-answer reference\nshaded = 95% bootstrap interval for the mean over questions ({lo:.2f}-{hi:.2f})", fontsize=10)
    fig.tight_layout(); fig.savefig(ROOT / "charts" / "per_question_scores.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8, 4))
    items = [("any hard fail", out["hard_fail_rates"]["any_hard_fail"]), ("wrong scope", out["hard_fail_rates"]["wrong_scope"]),
             ("invented citation (judge)", out["hard_fail_rates"]["invented_citation_judge"]), ("claim beyond data", out["hard_fail_rates"]["claim_beyond_data"])]
    for y, (lab, d) in enumerate(items):
        lo, hi = (S.wilson(d["answers"], d["of"]) if d["answers"] == 0 else d["ci95_bootstrap_over_questions"])
        ax.errorbar([d["rate"]], [y], xerr=[[d["rate"] - lo], [hi - d["rate"]]], fmt="o", color=OKABE["blue"], capsize=4, label="judge: 0 of 60\n(Wilson upper bound)" if y == 0 else None)
        if lab == "any hard fail":
            ol, oh = S.wilson(3, 60)
            ax.errorbar([3 / 60], [y], xerr=[[3 / 60 - ol], [oh - 3 / 60]], fmt="D", color=OKABE["verm"], capsize=4, label="owner: at least 3 of 60\n(Wilson; unresolved)")
    c = out["citations"]
    if c["unverified_rate"] is not None:
        y = len(items); ax.errorbar([c["unverified_rate"]], [y], xerr=[[c["unverified_rate"] - c["wilson95"][0]], [c["wilson95"][1] - c["unverified_rate"]]], fmt="s", color=OKABE["orange"], capsize=4)
        items.append(("citations not verified in Crossref/PubMed (Wilson)", {}))
    ax.set_yticks(range(len(items))); ax.set_yticklabels([i[0] for i in items]); ax.invert_yaxis(); ax.set_xlim(0, 0.2)
    ax.legend(fontsize=7, loc="lower right", bbox_to_anchor=(1.0, 0.1)); ax.set_xlabel("Rate among 60 answers (95% interval)"); ax.set_title("Hard-fail and citation rates: judge vs owner flags", fontsize=10)
    fig.tight_layout(); fig.savefig(ROOT / "charts" / "failure_rates.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(6.5, 5))
    if cs:
        conf = np.array([c for c, _ in cs]); out_ = np.array([o for _, o in cs]); bins = np.array([0, .2, .4, .6, .8, 1.0001])
        xs, ys, ns = [], [], []
        for i in range(5):
            m_ = (conf >= bins[i]) & (conf < bins[i + 1])
            if m_.sum(): xs.append(conf[m_].mean()); ys.append(out_[m_].mean()); ns.append(int(m_.sum()))
        ax.plot([0, 1], [0, 1], color=OKABE["grey"], ls="--", lw=1)
        ax.scatter(xs, ys, s=[30 + 12 * n for n in ns], color=OKABE["blue"], zorder=3)
        for x, y, n in zip(xs, ys, ns): ax.annotate(f"n={n}", (x, y), textcoords="offset points", xytext=(6, 6), fontsize=8)
    ax.set_xlim(0, 1); ax.set_ylim(-0.05, 1.05)
    ax.set_xlabel("Stated confidence (Part 6c, 0-1)"); ax.set_ylabel("Share of answers scoring at least half the rubric")
    ax.set_title("Reliability plot against the plan's proxy outcome\n(not the truth of the proposition; see report)", fontsize=10)
    fig.tight_layout(); fig.savefig(ROOT / "charts" / "reliability.png", dpi=160); plt.close(fig)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main()
