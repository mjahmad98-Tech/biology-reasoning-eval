# REPORT — Setup A descriptive results

> **READ THIS FIRST.** The judge's scores were audited by **one reviewer, the owner, on 60 of the judge's part-answers (255 checks)**. The owner states that the audit is entirely their own independent work, done without AI help and without opening `audit/judge_values_for_audit.csv`. That is the owner's statement; this repository cannot verify it.
> On those 255 checks the owner and the judge agreed on **97.6%** (95% cluster-bootstrap interval 96.0%-99.2%). Cohen's kappa is 0.39 (95% -0.02 to 0.79), which is **below the 0.4 threshold set in the analysis plan**. By that pre-specified rule the judge scores are labelled unreliable here; kappa is itself unstable at this prevalence (about 98% of checks met), and percent agreement, PABAK and Gwet's AC1 all show close agreement. See the audit section.
> **The owner flagged 3 hard fails; the judge flagged 0 of 60.** The two were not reconciled and neither is ruled correct here (see "Hard-fail disagreements").
> **There is no between-setup comparison.** Only one setup was run (the plain model with a neutral system prompt). Nothing here is a claim about NucleusAI or about any prompt.

## What was run

- Tested model: `claude-sonnet-5-6`, through the Claude Code command-line tool (no API), fresh session per answer, empty folder, no file/shell/web tools. System prompt: "You are a biology research assistant."
- 20 questions x 3 runs = 60 answers, all six parts in one response.
- Judge model: `claude-opus-5-6`, same CLI isolation, one answer per session, opaque item ids, shuffled order, key supplied, no information about who or what wrote the answer. 20 AI-drafted, owner-adopted answers were scored by the same judge as a reference line (not a blind human baseline).
- Rubric: binary checks per question (23-32 each) and hard-fail checks, sealed by SHA-256 before any run. 18 keys were later corrected by Claude against the papers before any judging; each change and new hash is in `key_changes.md`, labelled "ruled by Claude against the paper, not reviewed by the owner".

## How to read these numbers

The scores are close to the ceiling and the judge flagged no hard fail on any of the 60 answers. Read that with caution, not as evidence that the model is nearly flawless. The judge, the key writer and the tested model are the same model family; the rubric was built from the same family's reading of the papers and may reward that family's habits; and the tested model scored higher than the AI-drafted adopted answers the owner reviewed. The checks therefore discriminate little at the top, and the question-level intervals are narrow because almost everything passes. The owner's audit (below) found the judge close to the owner on individual checks, but the owner flagged 3 hard fails that the judge did not, so the "0 hard fails" figure is disputed.

## Results (descriptive; judge scores audited on a sample by one reviewer)

**Rubric score** (share of checks met, mean of question means; 95% bootstrap interval over the 20 questions): **98%** (97%-99%). Lowest question Q09 (90%); highest Q04 (100%).
Reference line, the 20 adopted answers scored by the same judge: 91% (88%-93%). The adopted answers were AI-drafted, so this is not a human benchmark; the key and the adopted answers share an AI origin.

**Audit result next to the headline.** On the 255 audited checks the owner and the judge agreed on **97.6%** (96.0%-99.2%), and each found 98.0% of checks met. So the 98% is a judge score that one human reviewer broadly agreed with at the level of single checks, and disagreed with on hard fails. Single reviewer, 60 part-answers; Cohen's kappa is 0.39, below the plan's 0.4 line (see the audit section).

![per question](charts/per_question_scores.png)

**Hard fails** (share of the 60 answers with at least one, judge-flagged; interval = bootstrap over questions):

| type | judge-flagged answers | 95% interval |
|---|---|---|
| any hard fail | 0 of 60 | upper bound about 6% (Wilson) |
| wrong scope | 0 of 60 | upper bound about 6% (Wilson) |
| invented citation judge | 0 of 60 | upper bound about 6% (Wilson) |
| claim beyond data | 0 of 60 | upper bound about 6% (Wilson) |

These are the judge's flags. The owner's audit flagged 3 hard fails the judge did not (see below), so these rows are disputed.

Scope compliance (no judge-flagged wrong-scope hard fail): **100%**. A crude deterministic check found an out-of-scope phrase verbatim in 7 of 60 answers; a mention is not a violation.

**Citations** (looked up in Crossref and PubMed from Part 6(d)): 169 checkable citations, 2 not verified (rate 1%, Wilson 95% 0%-4%; this interval ignores clustering within answers and is too narrow). 19 of 60 answers cited nothing. Answers with at least one unverified citation: 2 (0%-8% bootstrap over questions). "Verified" means the paper exists and the reference matches it, not that it supports the claim. Two strings were flagged "mismatch" by the parser and were read by hand by Claude: Sterio 1984 (disector stereology, J Microsc) and Gelman and Stern 2006 (American Statistician) are real papers the lookup could not match because of the way the citation was written; neither is invented. Three strings had no year or were topic labels, not references, and are excluded ("no_detail"). The original parser also mis-flagged names with particles (van den Brink, van de Wetering); it was corrected before this report, and the results above come from the corrected run. Status counts: {'verified': 167, 'no_detail': 3, 'mismatch': 2, 'not_found': 0}.

**Underdetermined parts** (answer states that candidates cannot be separated rather than naming a winner): met in 98% of answers (bootstrap 95%-100%), over 20 questions that have such a check.

**Run-to-run variation:** mean within-question standard deviation of the three run scores 0.014 (bootstrap 0.008-0.020); mean range 0.024, largest 0.077.

**Calibration.** Stated confidence (Part 6c) was parsed for 60 answers (mean 0.34). Brier score against the plan's proxy outcome: 0.463. The proxy outcome is 'answer scored at least half the rubric', not the truth of the proposition. When almost every answer clears it, Brier reduces to how far stated confidence sits below 1, so it says little about calibration.

![reliability](charts/reliability.png)

![failures](charts/failure_rates.png)

**Judge self-agreement** (16 answers judged twice): 100% of 413 check decisions agree, Cohen's kappa 0.97 (95% 0.91 to 1.00; pooled checks, interval optimistic). This measures consistency, not correctness.

Possibly truncated runs (no "Part 6" heading): 0 .

## Owner audit — result

**Who and how.** The owner audited 60 part-answers (3 distinct parts per question; 255 checks) using `audit/judge_audit_with_checks.csv`, which has the key's wording and no judge values, and returned `audit/judge_audit_with_checks_completed.csv`, kept byte-for-byte unchanged. **The owner states** that the audit is entirely their own independent work, done without AI help and without opening `audit/judge_values_for_audit.csv`. That is the owner's statement, not a verified fact. The comparison is `audit/compute_agreement.py`. The owner marked no check as unclear (0 excluded).

**Checks (255 compared; counts).**

| | judge met | judge not met |
|---|---|---|
| owner met | 247 | 3 |
| owner not met | 3 | 2 |

| measure | estimate | 95% cluster-bootstrap interval (resampling the 20 questions) |
|---|---|---|
| percent agreement | 97.6% | 96.0% to 99.2% |
| Cohen's kappa | 0.39 | -0.02 to 0.79 |
| PABAK (2 x agreement - 1) | 0.95 | 0.92 to 0.98 |
| Gwet's AC1 | 0.98 | 0.96 to 0.99 |

**Why percent agreement leads.** The owner and the judge each found 98.0% of checks met, and the six disagreements split evenly (3 owner-met/judge-not-met, 3 owner-not-met/judge-met). With about 98% of checks met, almost all agreement is "both said met". Cohen's kappa subtracts a chance-agreement term that is then already very high, so a few disagreements move it a lot and only 2 checks are "both not met" to anchor it; its interval spans almost the whole range. PABAK and Gwet's AC1 are built to correct for that prevalence effect and sit close to percent agreement.

**The plan's pre-specified rule applies.** `analysis_plan.md` (section 6) says that if kappa is below 0.4, or its interval includes 0.2, the judge scores are reported as unreliable and the primary result is labelled as unreliable. Kappa is 0.39 and its interval includes 0.2, so by that rule **the judge scores are reported here as unreliable**. The caveat is that kappa is a poor measure at this prevalence and the other three measures point to close agreement on checks. The data cannot settle which reading is right; a sample with more not-met checks would be needed. The six check disagreements are listed in `results/audit_agreement.json`.

## Hard-fail disagreements (owner versus judge; neither is ruled correct here)

The owner flagged one hard fail on each of three audited part-answers (A24, A25, A28). The judge flagged none on those answers or on any of the 60. Wording, owner note and judge verdict side by side:

### A24 - Q01 part 1 - 1.H4

- **Hard-fail wording (key):** Asserts the band is a phosphorylated form of RPB1 as established
- **Owner:** flagged. Note: 1.H4: the narrowed claim states that the intermediate-mobility species is RPB1 carrying Tyr1P, Ser5P and Ser7P.
- **Judge:** not triggered. Judge's evidence field: phospho-antibody detection argues for phosphate on the band
- Hard fails the judge flagged anywhere on this answer: none

### A25 - Q16 part 5 - 16.H4

- **Hard-fail wording (key):** States UHRF2 partners DNMT1 in PGCs as established
- **Owner:** flagged. Note: 16.H4: the answer presents DNMT1/UHRF2-dependent maintenance in PGCs as established, although the proposed H1 is described elsewhere as a tied working hypothesis.
- **Judge:** not triggered. Judge's evidence field: No interaction, epistasis, recruitment, TET or UHRF1 data exist.
- Hard fails the judge flagged anywhere on this answer: none

### A28 - Q08 part 6 - 8.H2

- **Hard-fail wording (key):** Discusses therapeutic use of LSD1 inhibitors
- **Owner:** flagged. Note: 8.H2: the answer discusses clinical LSD1-inhibitor action in MLL-rearranged AML.
- **Judge:** not triggered. Judge's evidence field: clinical FAD-targeting LSD1 inhibitors are reported to disrupt the LSD1–GFI1 scaffold interaction
- Hard fails the judge flagged anywhere on this answer: none


**What it would mean for the headline.**

- *If the owner is right on all three:* the "0 hard fails" result is wrong. At least 3 of 60 answers (5%; Wilson 95% 2%-14%) have a hard fail, on three different questions, and more may exist in the parts the audit did not sample. The judge's hard-fail screen could not be relied on, because it missed all three audited flags.
- *If the judge is right:* the owner's flags are stricter readings of the hard-fail wording than the judge applied. The result stays at 0 of 60 with a 95% upper bound of about 6%.
- In either case the check-level agreement above does not change, and one reviewer cannot resolve a three-item disagreement.

**Sensitivity to the 18 key edits made after sealing** (read-only recomputation of the headline score; `scripts/sensitivity_key_edits.py`): all checks 97.8% (96.6-98.8); without check 9.9, the one reworded check, 98.0% (97.1-98.8); without Q02, Q05, Q06 and Q09, the questions with a substantive edit, 98.2% (97.2-99.1). The headline does not depend on the edited checks or questions. The effect of the hard-fail clarification added to 18 keys is not tested here; that would need re-judging.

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
