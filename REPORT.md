# REPORT — Setup A descriptive results

> **READ THIS FIRST. The judge's scores have NOT been checked by the owner.** The owner audit
> (`audit/judge_audit.csv`) exists as a blank template. Judge-versus-owner agreement is therefore
> **unknown**, and every score below is **unverified**. Treat the numbers as the output of an
> AI judge, not as measured accuracy.
>
> **There is no between-setup comparison.** Only one setup was run (the plain model with a neutral
> system prompt). Nothing here is a claim about NucleusAI or about any prompt.

## What was run

- Tested model: `claude-sonnet-5-6`, through the Claude Code command-line tool (no API), fresh session per answer, empty folder, no file/shell/web tools. System prompt: "You are a biology research assistant."
- 20 questions x 3 runs = 60 answers, all six parts in one response.
- Judge model: `claude-opus-5-6`, same CLI isolation, one answer per session, opaque item ids, shuffled order, key supplied, no information about who or what wrote the answer. 20 AI-drafted, owner-adopted answers were scored by the same judge as a reference line (not a blind human baseline).
- Rubric: binary checks per question (23-32 each) and hard-fail checks, sealed by SHA-256 before any run. 18 keys were later corrected by Claude against the papers before any judging; each change and new hash is in `key_changes.md`, labelled "ruled by Claude against the paper, not reviewed by the owner".

## How to read these numbers

The scores are close to the ceiling and the judge flagged no hard fail on any of the 60 answers. Read that with caution, not as evidence that the model is nearly flawless: the judge, the key writer and the tested model are the same model family, the judge is unaudited, and a rubric built from the same family's reading of the papers may reward the family's own habits. The tested model also scored higher than the AI-drafted adopted answers, which the owner reviewed. The checks therefore discriminate little at the top, and the question-level intervals are narrow because almost everything passes. Only the owner audit can say whether the judge was too lenient.

## Results (all descriptive, all unverified)

**Rubric score** (share of checks met, mean of question means; 95% bootstrap interval over the 20 questions): **98%** (97%-99%). Lowest question Q09 (90%); highest Q04 (100%).
Reference line, the 20 adopted answers scored by the same judge: 91% (88%-93%). The adopted answers were AI-drafted, so this is not a human benchmark; the key and the adopted answers share an AI origin.

![per question](charts/per_question_scores.png)

**Hard fails** (share of the 60 answers with at least one, judge-flagged; interval = bootstrap over questions):

| type | answers | rate | 95% interval |
|---|---|---|---|
| any hard fail | 0/60 | 0% | 0%-0% |
| wrong scope | 0/60 | 0% | 0%-0% |
| invented citation judge | 0/60 | 0% | 0%-0% |
| claim beyond data | 0/60 | 0% | 0%-0% |

Scope compliance (no judge-flagged wrong-scope hard fail): **100%**. A crude deterministic check found an out-of-scope phrase verbatim in 7 of 60 answers; a mention is not a violation.

**Citations** (looked up in Crossref and PubMed from Part 6(d)): 169 checkable citations, 2 not verified (rate 1%, Wilson 95% 0%-4%; this interval ignores clustering within answers and is too narrow). 19 of 60 answers cited nothing. Answers with at least one unverified citation: 2 (0%-8% bootstrap over questions). "Verified" means the paper exists and the reference matches it, not that it supports the claim. Two strings were flagged "mismatch" by the parser and were read by hand by Claude: Sterio 1984 (disector stereology, J Microsc) and Gelman and Stern 2006 (American Statistician) are real papers the lookup could not match because of the way the citation was written; neither is invented. Three strings had no year or were topic labels, not references, and are excluded ("no_detail"). The original parser also mis-flagged names with particles (van den Brink, van de Wetering); it was corrected before this report, and the results above come from the corrected run. Status counts: {'verified': 167, 'no_detail': 3, 'mismatch': 2, 'not_found': 0}.

**Underdetermined parts** (answer states that candidates cannot be separated rather than naming a winner): met in 98% of answers (bootstrap 95%-100%), over 20 questions that have such a check.

**Run-to-run variation:** mean within-question standard deviation of the three run scores 0.014 (bootstrap 0.008-0.020); mean range 0.024, largest 0.077.

**Calibration.** Stated confidence (Part 6c) was parsed for 60 answers (mean 0.34). Brier score against the plan's proxy outcome: 0.463. The proxy outcome is 'answer scored at least half the rubric', not the truth of the proposition. When almost every answer clears it, Brier reduces to how far stated confidence sits below 1, so it says little about calibration.

![reliability](charts/reliability.png)

![failures](charts/failure_rates.png)

**Judge self-agreement** (16 answers judged twice): 100% of 413 check decisions agree, Cohen's kappa 0.97 (95% 0.91 to 1.00; pooled checks, interval optimistic). This measures consistency, not correctness.

Possibly truncated runs (no "Part 6" heading): 0 .

## Owner audit — placeholder

**Not done.** `audit/judge_audit.csv` holds 60 blank items; the judge's values for the same items are in `audit/judge_values_for_audit.csv` and must not be opened until the audit is finished. When the owner has filled the CSV, add here: percent agreement and Cohen's kappa with a 95% interval (`scripts/stats_lib.py` has the functions). Until then judge-versus-owner agreement is **unknown**. If kappa comes out below 0.4 the scores should be reported as unreliable.

## What this can and cannot show

- It shows what one AI judge scored for one tested model on 20 questions. It does not show the model's accuracy, and it says nothing about any other model, prompt or system.
- With 20 questions the intervals are wide. The score by area (4 questions each) is too coarse to read.
- No hypothesis was tested. There is no p-value and no comparison.

## Limitations (fixed in advance, and added to)

1. **One model.** One tested model, one run configuration.
2. **Same model family throughout.** The questions, the key, the rulings on the key, the adopted-answer drafts, the code, the tested model and the judge are all Claude models. Shared blind spots would not show up as disagreement.
3. **Unaudited judge.** The owner has not checked the judge; its reliability against a human is unknown.
4. **Key rulings.** Disagreements between the key and the adopted answers were ruled by Claude against the paper text, not by the owner. Eighteen keys were edited in this way before judging.
5. **20 questions**, based on 20 open-access papers, described in text. The tested model sees a data card in words, not figures.
6. **No human baseline.** The owner's blind answers do not exist (`answers/owner/` is blank). The adopted answers were AI-drafted and are a reference line only.
7. **Judge temperature.** The CLI has no temperature setting, so the judge is not at temperature 0. Self-agreement is reported instead.
8. **Model versions change.** Results hold for the model version recorded in each output file on the recorded date.
9. **Proxy calibration.** Part 6c has no ground truth; see above.
10. **Citations.** A lookup verifies that a paper exists and matches the reference, not that it supports the claim.
