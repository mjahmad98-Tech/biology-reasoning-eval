"""Write REPORT.md from results/summary.json so no number is typed by hand."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
pc = lambda x: f"{100 * x:.0f}%"
pct1 = lambda x: f"{100 * x:.1f}%"
ci = lambda a: f"{100 * a[0]:.0f}%-{100 * a[1]:.0f}%"
A = json.loads((ROOT / "results" / "audit_agreement.json").read_text(encoding="utf-8"))
K = json.loads((ROOT / "results" / "key_edit_sensitivity.json").read_text(encoding="utf-8"))
import sys as _s; _s.path.insert(0, str(ROOT / "scripts")); import stats_lib as _S
hfrow = lambda v: (f"0 of {v['of']}; 95% upper bound {100 * _S.wilson(0, v['of'])[1]:.0f}%" if v["answers"] == 0 else f"{v['answers']}/{v['of']}") 
HFMD = (ROOT / "results" / "audit_hard_fail_disagreements.md").read_text(encoding="utf-8").split("\n", 2)[2].replace("## ", "### ")
hf = S["hard_fail_rates"]; c = S["citations"]; c_ = A["confusion"]; cal = S["calibration"]; ju = S["judge_self_agreement"]; ud = S["underdetermined_handling"]; rr = S["run_to_run"]
lines = f"""# REPORT — Setup A descriptive results

> **READ THIS FIRST.** The judge's scores were audited by **one reviewer, the owner, on 60 of the judge's part-answers (255 checks)**. The owner states that the audit is entirely their own independent work, done without AI help and without opening `audit/judge_values_for_audit.csv`. That is the owner's statement; this repository cannot verify it.
> On those 255 checks the owner and the judge agreed on **{pct1(A['point']['agree'])}** (95% cluster-bootstrap interval {pct1(A['ci95_cluster_bootstrap']['agree'][0])}-{pct1(A['ci95_cluster_bootstrap']['agree'][1])}). Cohen's kappa is {A['point']['kappa']:.2f} (95% {A['ci95_cluster_bootstrap']['kappa'][0]:.2f} to {A['ci95_cluster_bootstrap']['kappa'][1]:.2f}), which is **below the 0.4 threshold set in the analysis plan**. By that pre-specified rule the judge scores are labelled unreliable here; kappa is itself unstable at this prevalence (about 98% of checks met), and percent agreement, PABAK and Gwet's AC1 all show close agreement. See the audit section.
> **The owner flagged 3 hard fails; the judge flagged 0 of 60.** The two were not reconciled and neither is ruled correct here (see "Hard-fail disagreements").
> **There is no between-setup comparison.** Only one setup was run (the plain model with a neutral system prompt). Nothing here is a claim about NucleusAI or about any prompt.

## What was run

- Tested model: `{', '.join(S['tested_model'])}`, through the Claude Code command-line tool (no API), fresh session per answer, empty folder, no file/shell/web tools. System prompt: "You are a biology research assistant."
- 20 questions x 3 runs = {S['n_model_answers']} answers, all six parts in one response.
- Judge model: `{', '.join(S['judge_model'])}`, same CLI isolation, one answer per session, opaque item ids, shuffled order, key supplied, no information about who or what wrote the answer. {S['n_adopted_scored']} AI-drafted, owner-adopted answers were scored by the same judge as a reference line (not a blind human baseline).
- Rubric: binary checks per question (23-32 each) and hard-fail checks, sealed by SHA-256 before any run. 18 keys were later corrected by Claude against the papers before any judging; each change and new hash is in `key_changes.md`, labelled "ruled by Claude against the paper, not reviewed by the owner".

## How to read these numbers

The scores are close to the ceiling and the judge flagged no hard fail on any of the 60 answers. Read that with caution, not as evidence that the model is nearly flawless. The judge, the key writer and the tested model are the same model family; the rubric was built from the same family's reading of the papers and may reward that family's habits; and the tested model scored higher than the AI-drafted adopted answers the owner reviewed. The checks therefore discriminate little at the top, and the question-level intervals are narrow because almost everything passes. The owner's audit (below) found the judge close to the owner on individual checks, but the owner flagged 3 hard fails that the judge did not, so the "0 hard fails" figure is disputed.

## Results (descriptive; judge scores audited on a sample by one reviewer)

**Rubric score** (share of checks met, mean of question means; 95% bootstrap interval over the 20 questions): **{pc(S['score']['mean_of_question_means'])}** ({ci(S['score']['ci95'])}). Lowest question {S['score']['min_question'][0]} ({pc(S['score']['min_question'][1])}); highest {S['score']['max_question'][0]} ({pc(S['score']['max_question'][1])}).
Reference line, the {S['n_adopted_scored']} adopted answers scored by the same judge: {pc(S['adopted_reference']['mean'])} ({ci(S['adopted_reference']['ci95'])}). The adopted answers were AI-drafted, so this is not a human benchmark; the key and the adopted answers share an AI origin.

**Audit result next to the headline.** On the 255 audited checks the owner and the judge agreed on **{pct1(A['point']['agree'])}** ({pct1(A['ci95_cluster_bootstrap']['agree'][0])}-{pct1(A['ci95_cluster_bootstrap']['agree'][1])}), and each found {pct1(A['owner_met_rate'])} of checks met. So the 98% is a judge score that one human reviewer broadly agreed with at the level of single checks, and disagreed with on hard fails. Single reviewer, 60 part-answers; Cohen's kappa is {A['point']['kappa']:.2f}, below the plan's 0.4 line (see the audit section).

![per question](charts/per_question_scores.png)

**Hard fails** (share of the {S['n_model_answers']} answers with at least one, judge-flagged; interval = bootstrap over questions):

| type | judge-flagged answers | 95% interval |
|---|---|---|
""" + "\n".join(f"| {k.replace('_',' ')} | {v['answers']} of {v['of']} | " + (f"upper bound about {100 * _S.wilson(0, v['of'])[1]:.0f}% (Wilson)" if v['answers'] == 0 else f"{pc(v['rate'])} ({ci(v['ci95_bootstrap_over_questions'])})") + " |" for k, v in hf.items()) + f"""

These are the judge's flags. The owner's audit flagged 3 hard fails the judge did not (see below), so these rows are disputed.

Scope compliance (no judge-flagged wrong-scope hard fail): **{pc(S['scope_compliance_rate'])}**. A crude deterministic check found an out-of-scope phrase verbatim in {S['scope_term_flag']['answers_mentioning_an_out_of_scope_phrase_verbatim']} of {S['scope_term_flag']['of']} answers; a mention is not a violation.

**Citations** (looked up in Crossref and PubMed from Part 6(d)): {c['citations_checkable']} checkable citations, {c['unverified']} not verified (rate {pc(c['unverified_rate']) if c['unverified_rate'] is not None else 'n/a'}, Wilson 95% {ci(c['wilson95']) if c['unverified_rate'] is not None else 'n/a'}; this interval ignores clustering within answers and is too narrow). {c['answers_citing_nothing']} of {c['answers_total']} answers cited nothing. Answers with at least one unverified citation: {c['answers_with_an_unverified_citation']} ({ci(c['answers_with_unverified_ci95_bootstrap'])} bootstrap over questions). "Verified" means the paper exists and the reference matches it, not that it supports the claim. Two strings were flagged "mismatch" by the parser and were read by hand by Claude: Sterio 1984 (disector stereology, J Microsc) and Gelman and Stern 2006 (American Statistician) are real papers the lookup could not match because of the way the citation was written; neither is invented. Three strings had no year or were topic labels, not references, and are excluded ("no_detail"). The original parser also mis-flagged names with particles (van den Brink, van de Wetering); it was corrected before this report, and the results above come from the corrected run. Status counts: {c['status_counts']}.

**Underdetermined parts** (answer states that candidates cannot be separated rather than naming a winner): met in {pc(ud['rate_met']) if ud['rate_met'] is not None else 'n/a'} of answers (bootstrap {ci(ud['ci95']) if ud['ci95'] else 'n/a'}), over {ud['questions_with_tie_check']} questions that have such a check.

**Run-to-run variation:** mean within-question standard deviation of the three run scores {rr['mean_sd_within_question']:.3f} (bootstrap {rr['ci95'][0]:.3f}-{rr['ci95'][1]:.3f}); mean range {rr['mean_range']:.3f}, largest {rr['max_range']:.3f}.

**Calibration.** Stated confidence (Part 6c) was parsed for {cal['n_with_confidence']} answers (mean {cal['mean_stated_confidence']:.2f}). Brier score against the plan's proxy outcome: {cal['brier_against_proxy']:.3f}. {cal['caveat']}

![reliability](charts/reliability.png)

![failures](charts/failure_rates.png)

**Judge self-agreement** ({ju['answers_repeated']} answers judged twice): {pc(ju['percent_agreement'])} of {ju['checks_compared']} check decisions agree, Cohen's kappa {ju['kappa']:.2f} (95% {ju['kappa_ci95'][0]:.2f} to {ju['kappa_ci95'][1]:.2f}; pooled checks, interval optimistic). This measures consistency, not correctness.

Possibly truncated runs (no "Part 6" heading): {len(S['possibly_truncated_runs'])} {S['possibly_truncated_runs'] if S['possibly_truncated_runs'] else ''}.

## Owner audit — result

**Who and how.** The owner audited 60 part-answers (3 distinct parts per question; 255 checks) using `audit/judge_audit_with_checks.csv`, which has the key's wording and no judge values, and returned `audit/judge_audit_with_checks_completed.csv`, kept byte-for-byte unchanged. **The owner states** that the audit is entirely their own independent work, done without AI help and without opening `audit/judge_values_for_audit.csv`. That is the owner's statement, not a verified fact. The comparison is `audit/compute_agreement.py`. The owner marked no check as unclear ({A['n_unclear_excluded']} excluded).

**Checks (255 compared; counts).**

| | judge met | judge not met |
|---|---|---|
| owner met | {c_['owner_met_judge_met']} | {c_['owner_met_judge_not_met']} |
| owner not met | {c_['owner_not_met_judge_met']} | {c_['owner_not_met_judge_not_met']} |

| measure | estimate | 95% cluster-bootstrap interval (resampling the 20 questions) |
|---|---|---|
| percent agreement | {pct1(A['point']['agree'])} | {pct1(A['ci95_cluster_bootstrap']['agree'][0])} to {pct1(A['ci95_cluster_bootstrap']['agree'][1])} |
| Cohen's kappa | {A['point']['kappa']:.2f} | {A['ci95_cluster_bootstrap']['kappa'][0]:.2f} to {A['ci95_cluster_bootstrap']['kappa'][1]:.2f} |
| PABAK (2 x agreement - 1) | {A['point']['pabak']:.2f} | {A['ci95_cluster_bootstrap']['pabak'][0]:.2f} to {A['ci95_cluster_bootstrap']['pabak'][1]:.2f} |
| Gwet's AC1 | {A['point']['ac1']:.2f} | {A['ci95_cluster_bootstrap']['ac1'][0]:.2f} to {A['ci95_cluster_bootstrap']['ac1'][1]:.2f} |

**Why percent agreement leads.** The owner and the judge each found {pct1(A['owner_met_rate'])} of checks met, and the six disagreements split evenly ({c_['owner_met_judge_not_met']} owner-met/judge-not-met, {c_['owner_not_met_judge_met']} owner-not-met/judge-met). With about 98% of checks met, almost all agreement is "both said met". Cohen's kappa subtracts a chance-agreement term that is then already very high, so a few disagreements move it a lot and only {c_['owner_not_met_judge_not_met']} checks are "both not met" to anchor it; its interval spans almost the whole range. PABAK and Gwet's AC1 are built to correct for that prevalence effect and sit close to percent agreement.

**The plan's pre-specified rule applies.** `analysis_plan.md` (section 6) says that if kappa is below 0.4, or its interval includes 0.2, the judge scores are reported as unreliable and the primary result is labelled as unreliable. Kappa is {A['point']['kappa']:.2f} and its interval includes 0.2, so by that rule **the judge scores are reported here as unreliable**. The caveat is that kappa is a poor measure at this prevalence and the other three measures point to close agreement on checks. The data cannot settle which reading is right; a sample with more not-met checks would be needed. The six check disagreements are listed in `results/audit_agreement.json`.

## Hard-fail disagreements (owner versus judge; neither is ruled correct here)

The owner flagged one hard fail on each of three audited part-answers (A24, A25, A28). The judge flagged none on those answers or on any of the 60. Wording, owner note and judge verdict side by side:

{HFMD}

**What it would mean for the headline.**

- *If the owner is right on all three:* the "0 hard fails" result is wrong. At least 3 of 60 answers (5%; Wilson 95% {100 * _S.wilson(3, 60)[0]:.0f}%-{100 * _S.wilson(3, 60)[1]:.0f}%) have a hard fail, on three different questions, and more may exist in the parts the audit did not sample. The judge's hard-fail screen could not be relied on, because it missed all three audited flags.
- *If the judge is right:* the owner's flags are stricter readings of the hard-fail wording than the judge applied. The result stays at 0 of 60 with a 95% upper bound of about {100 * _S.wilson(0, 60)[1]:.0f}%.
- In either case the check-level agreement above does not change, and one reviewer cannot resolve a three-item disagreement.

**Sensitivity to the 18 key edits made after sealing** (read-only recomputation of the headline score; `scripts/sensitivity_key_edits.py`): all checks {100 * K['all_checks'][0]:.1f}% ({100 * K['all_checks'][1][0]:.1f}-{100 * K['all_checks'][1][1]:.1f}); without check 9.9, the one reworded check, {100 * K['without_check_9.9'][0]:.1f}% ({100 * K['without_check_9.9'][1][0]:.1f}-{100 * K['without_check_9.9'][1][1]:.1f}); without Q02, Q05, Q06 and Q09, the questions with a substantive edit, {100 * K['without_Q02_Q05_Q06_Q09'][0]:.1f}% ({100 * K['without_Q02_Q05_Q06_Q09'][1][0]:.1f}-{100 * K['without_Q02_Q05_Q06_Q09'][1][1]:.1f}). The headline does not depend on the edited checks or questions. The effect of the hard-fail clarification added to 18 keys is not tested here; that would need re-judging.

## What this can and cannot show

- It shows what one AI judge scored for one tested model on 20 questions. It does not show the model's accuracy, and it says nothing about any other model, prompt or system.
- With 20 questions the intervals are wide. The score by area (4 questions each) is too coarse to read.
- No hypothesis was tested. There is no p-value and no comparison.

## Limitations (fixed in advance, and added to)

1. **One model.** One tested model, one run configuration.
2. **Same model family throughout** (the human audit is the only non-AI check, and it is one person). The questions, the key, the rulings on the key, the adopted-answer drafts, the code, the tested model and the judge are all Claude models. Shared blind spots would not show up as disagreement.
3. **Single-reviewer audit.** One reviewer, the owner, audited 60 part-answers (255 checks); the owner states the audit was independent, which cannot be verified here. Kappa is below the plan's 0.4 threshold, and the owner's 3 hard-fail flags are unreconciled with the judge's 0 of 60. The audit covered a sample of parts, not every check.
4. **Key rulings.** Disagreements between the key and the adopted answers were ruled by Claude against the paper text, not by the owner. Eighteen keys were edited in this way before judging.
5. **20 questions**, based on 20 open-access papers, described in text. The tested model sees a data card in words, not figures.
6. **No human baseline.** The owner's blind answers do not exist (`answers/owner/` is blank). The adopted answers were AI-drafted and are a reference line only.
7. **Judge temperature.** The CLI has no temperature setting, so the judge is not at temperature 0. Self-agreement is reported instead.
8. **Model versions change.** Results hold for the model version recorded in each output file on the recorded date.
9. **Proxy calibration.** Part 6c has no ground truth; see above.
10. **Citations.** A lookup verifies that a paper exists and matches the reference, not that it supports the claim.
"""
(ROOT / "REPORT.md").write_text(lines, encoding="utf-8", newline="\n")
print("REPORT.md written", len(lines))
