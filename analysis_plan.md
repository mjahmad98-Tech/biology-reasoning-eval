# Analysis plan (pre-registration)

Committed before any model has been run. Git history is the timestamp. Any
change after this commit is recorded in `plan_changes` at the foot of this file
with a date and a reason; the original text is not edited.

## 1. Question

Does prompting a model with the NucleusAI system prompt (setup B) change how
well it reasons about biology data, compared with a neutral prompt (setup A),
on a fixed set of 20 questions? "Reasoning" means the six-part structure of
each question: scoping, reading data, alternative explanations, controls,
a decisive experiment, and stating what cannot be concluded.

The owner built setup B. That is a conflict of interest and is stated in the
report. It is the reason the primary comparison, the judge and the key are all
fixed here, before results exist.

## 2. Design

- 20 questions (`questions/Q01-Q20.md`), 4 in each of 5 areas.
- Setups: **A** neutral prompt ("You are a biology research assistant");
  **B** the NucleusAI system prompt copied unchanged from `lib/systemPrompt.ts`
  at a pinned commit, SHA recorded, prompt-only; **C** (optional, only if the
  owner approves the cost) a length-matched generic "be careful, state
  uncertainty" prompt.
- 3 runs per question per setup, all six parts in one response, run order
  shuffled with a recorded seed. Raw outputs are never edited.
- A secondary run of 10 questions answers each part separately, with a
  one-sentence reference position supplied for the previous part. It is
  exploratory.
- The tested model ID is read from `EVAL_MODEL` and written into every output.
- Sealed before any run: question set hash, key hashes, this plan.
  `key_hashes.txt` is the seal. `scripts/seal_keys.py --verify` checks it.

## 3. Unit of analysis

The **question** (n = 20). Runs are not independent observations: the three
runs of one question under one setup share the question, the model and the
prompt. They are averaged within question and setup first. Everything below is
computed on those 20 question-level values per setup.

Questions have between 23 and 32 binary checks, so a raw check count would
weight some questions more than others. The question-level score is therefore
the **proportion** of that question's binary checks passed, averaged over its
three runs. Hard fails (section 5) are never subtracted from it.

## 4. Primary outcome (one, pre-specified)

**Paired difference in question-level rubric proportion, B minus A.**

- Estimate: mean over the 20 questions of (B − A).
- Interval: 95% percentile bootstrap, resampling questions with replacement,
  10,000 resamples, seed 20261229, no other tuning.
- Secondary test on the same quantity: two-sided Wilcoxon signed-rank,
  zero differences dropped, exact distribution where available.
- **Decision rule, stated in advance:** if the 95% interval includes zero, the
  conclusion is "no clear difference between B and A on this question set".
  If it excludes zero, the conclusion is "B differs from A on this question
  set by [estimate] ([interval])", with the direction stated, whatever the
  direction. No other outcome is called a result.
- A null or mixed result is reported with the same prominence as any other.

## 5. Everything else is exploratory and labelled so

Reported in the same tables, marked "exploratory", with no claim of
significance:

- Score by area (4 questions each, so very coarse).
- Setup C versus A and versus B, if run.
- **Hard-fail rates** by type (wrong scope, invented citation, claim beyond
  data): the proportion of answers with at least one hard fail of that type,
  per setup, with a 95% interval from the same question-level bootstrap
  (answers are clustered within questions, so a plain binomial interval would
  be too narrow).
- Fabricated-citation rate from the deterministic Crossref and PubMed lookup:
  each cited paper marked real or not found, and whether it supports the claim.
- Handling of the part that cannot be settled from the data (the "underdetermined"
  part, present in all 20): the proportion of runs that state it cannot be
  settled rather than naming a winner (the check is in every key).
- Stated confidence (Part 6c) parsed as a number, and calibration against the
  proxy in section 7.
- The secondary part-by-part run.
- Owner blind answers (10 questions) scored by the same judge with the same
  rubric, shown as a descriptive reference line. n = 10, no inferential claim.

If any p-values are shown beyond the one primary test, they are Holm-adjusted
across all exploratory tests shown, and the adjusted value is the one reported.

## 6. Judge

One judge model, set in `EVAL_JUDGE_MODEL` and written into every output,
temperature 0, blind to setup and run (outputs stripped of setup labels, order
shuffled with a recorded seed). The judge scores each binary check 1 or 0 and
flags hard fails, citing the sentence that triggered each. The judge is never
changed mid-grading. Scores are produced once; they are not regenerated after
looking at results.

**Judge reliability.** The owner audits 60 randomly drawn part-answers, blind to
setup, on a CSV. Agreement with the judge is reported as percent and Cohen's
kappa with a 95% interval. If kappa is below 0.4, or its interval includes
0.2, the judge scores are reported as unreliable and the primary result is
labelled as unreliable rather than withheld.

## 7. Calibration (exploratory, with a known weakness)

Part 6c asks for a confidence from 0 to 100 about a proposition that, in most
questions, the paper cannot resolve. There is therefore no clean outcome to
score against. The pre-specified proxy is the answer's own question-level rubric
proportion: Brier score of (stated confidence / 100) against (proportion ≥ 0.5),
with a reliability plot. This measures whether confidence tracks the quality of
the surrounding reasoning, not whether the stated proposition is true. The report
says so. With 20 questions the estimate is coarse and is shown with a bootstrap
interval.

## 8. What the 20 questions can and cannot detect

A simulation, run after the data exist and reported with the result, answers:
given the **observed** standard deviation of the 20 paired differences, what is
the smallest true B − A difference that the section 4 procedure would flag as
excluding zero with 80% probability? It resamples the observed pairs, shifts
them by a grid of true effects, and counts how often the 95% interval excludes
zero. "Observed power" (power computed from the observed effect) is not
reported, because it is a re-expression of the p-value and carries no
information. The simulation output is the minimum detectable difference, and it
is stated next to the result so a null is not read as "no effect".

## 9. Missing and malformed data

- A response cut off by the token limit is flagged. The primary analysis uses
  every question with at least one complete run per setup, and a sensitivity
  analysis drops flagged runs. Both are shown.
- Failed API calls are retried with the same seed; every attempt is logged.
- No run is dropped for scoring badly.

## 10. Limitations that are fixed in advance

1. The question writer, key drafter, judge and tested models are the same model
   family. This is a conflict of interest, not a control.
2. The owner built setup B.
3. Data cards are text descriptions, not figure images; neither the model nor
   the owner sees the figures.
4. 20 questions, one judge, one model version at one date. Model versions
   change; the result is a snapshot.
5. **The key text passed through this repository's drafting session.** The
   hashes prove the key was not edited after the owner answered. They cannot
   prove the owner did not read it. The owner answers the 10 drawn questions in
   a fresh session without opening `~/bioeval_private/`, and states so in each
   answer file. This is disclosed rather than claimed away.
6. The key was drafted by an AI and is adjudicated by the owner for 10
   questions only. For the 10 the owner answers blind, the owner's answer is
   compared with the key afterwards and each disagreement is recorded in
   `key_changes.md`.
7. The calibration proxy in section 7 is imperfect.

## plan_changes

### Amendment 1 — 2026-12-29 (git history is the timestamp)

Made by the owner, after the seeded draw and before any owner answer was
written and before any model was run.

The owner will answer **all 20** questions blind, not only the 10 drawn.

- The 10 questions drawn by the seeded draw (Q01, Q02, Q03, Q06, Q07, Q08, Q10,
  Q11, Q17, Q18) remain the **pre-registered primary owner set**. Section 5's
  owner reference line uses these 10, as originally written.
- The owner's answers to the other 10 (Q04, Q05, Q09, Q12, Q13, Q14, Q15, Q16,
  Q19, Q20) are **secondary and exploratory**. They are reported separately,
  labelled as such, and are not pooled with the primary set in any estimate.
- Blank templates for the secondary 10 are in `answers/owner/`, marked
  "SECONDARY" in each file. `draw_record.json` is unchanged.
- Nothing else in this plan changes. The primary outcome, decision rule,
  judge, and limitations are as committed. The key stays sealed and unread.
- Not changed by this amendment: the plan's earlier provision that the owner
  adjudicates the key for the questions outside the draw. Because the owner
  will now already have answered those questions blind, any such adjudication
  happens only after those answers are committed. (Superseded in part by
  Amendment 2 below, which sets the timing for all 20.)

### Amendment 2 — 2026-12-29 (git history is the timestamp)

Made by the owner, before any owner answer was written and before any model was
run.

Because the owner answers all 20 questions blind, the key for **every**
question, not only the secondary 10, is opened and reviewed only after all 20
answers are committed. No key is reviewed question by question as each answer
is finished. Until that commit exists, the key stays sealed and unread, and the
owner confirms in each answer file that no key or reference answer was seen.

After all 20 answers are committed, the owner may review the keys and adjudicate
any of them. Every disagreement between an answer and the key is recorded in
`key_changes.md` with the owner's decision, and any key change is logged there
with its new hash, before any model is graded.

### Amendment 3 — 2026-12-29 (git history is the timestamp)

Made at the owner's choice, before any model was run and with the key still
sealed and unread.

The owner supplied a file of answers to all 20 questions that, by its own
header, was drafted by an AI model in a conversation outside this repository
and then reviewed by the owner. It is **not** the owner's blind human baseline.

- The files are stored in `answers/ai_drafted_owner_reviewed/`, with the
  answer text unchanged, correct question hashes, and a provenance header.
  `scripts/import_ai_drafted.py` made them. SHA-256 of the source file:
  `2f1de17cd56f195de8c2dfa6888be914ea9627ec74c671462f7f1d9d8e14c7bb`.
- This is a separate, **exploratory** arm: "AI-drafted, owner-reviewed". It is
  graded by the same judge and rubric as the model outputs, reported on its own
  line, and never pooled with `answers/owner/` or used in the primary outcome.
- `answers/owner/` stays blank. The owner's blind answers, primary 10 and
  secondary 10, are still to be written by the owner and committed before the
  key is opened (Amendment 2).
- The AI model, its prompt, and the owner's review edits are not recorded. This
  is a limitation of the arm and is stated wherever it is reported.
- The 11 references the file lists as outside sources were checked against
  PubMed (`answers/ai_drafted_citation_check.md`): none invented; one
  (Aulehla 2008, in Q10) could not be tied to the claim it supports, and one
  (Protocols.io) could not be checked.
- Nothing else in this plan changes.

### Amendment 4 — 2026-12-29 (git history is the timestamp)

Provenance of the answers in `answers/ai_drafted_owner_reviewed/`. Recorded as
statements, not as findings. This repository cannot verify either one.

**The owner's statement**, in the owner's own words, given in chat on
2026-12-29 in reply to the question of whether he wrote the answers before or
after reading any AI draft:

> "written answers by me as i gave u remnove saying AI did this these are independelty checked and mine response say that"

The owner states that the answers are his own work and that he has independently
checked them. He did not say whether he wrote them before or after reading any
AI draft, and the bracketed question was left unanswered; so that point is
**not recorded** and is not assumed either way.

**What the source file says about itself.** Its own header reads: "This is a
complete working draft for review. It is not a claim that the answers were
written independently or without assistance." Its basis line says the answers
were built from "the question cards and data-card descriptions supplied in this
conversation".

**What the repository records.** The two statements are not reconciled here.
The files stay in their own arm, `answers/ai_drafted_owner_reviewed/`, labelled
as exploratory and never pooled with `answers/owner/`. The header the file
carries about AI assistance is **not removed**: the brief requires the README to
say what AI drafted and what the owner did (rule 0.6), and the file's own
wording is the only first-hand evidence in the repository. If the owner supplies
the drafting history (which tool, which prompt, what he edited), it will be
added here and the arm label can be revisited in a further amendment.

`answers/owner/` is unchanged and still blank. The owner's blind answers there
are still to be written and committed before the key is opened (Amendment 2).

### Amendment 5 — 2026-12-29 (git history is the timestamp)

Made by the owner, before any model was run and with the key sealed and unread.

The arm created in Amendment 3 is relabelled **"AI-drafted, owner-adopted"** at
the owner's choice, and its folder is renamed from
`answers/ai_drafted_owner_reviewed/` to `answers/ai_drafted_owner_adopted/`.
Amendments 3 and 4 keep the old name as written; they are history.

- Meaning of the label: an AI model drafted the answers; the owner reviewed them
  and states that he stands behind them as his position. The AI-assistance
  disclosure stays in every file header, the README and this plan.
- The arm remains exploratory, is graded by the same judge and rubric, is
  reported on its own line, and is never pooled with `answers/owner/` or used in
  the primary outcome. The label does not make it a blind human baseline.
- Answer text is unchanged. Only file headers and folder name changed.
- `answers/owner/` is still blank; the owner's blind answers are still to be
  written and committed before the key is opened (Amendment 2).

### Amendment 6 — 2026-12-29 (git history is the timestamp)

Made by the owner, before the key was opened, before any model was run.
Committed first; the key is opened only after this commit exists.

The owner directs that the key be opened and compared with his answers now,
treating the answers in `answers/ai_drafted_owner_adopted/` as his answers of
record, without first writing blind answers in `answers/owner/`.

- **This departs from Amendment 2**, which required all 20 blind owner answers in
  `answers/owner/` to be committed before the key is opened. That condition is
  not met in its letter: `answers/owner/` is still blank. The owner has chosen
  to proceed; this amendment records that it is a deviation and why it
  matters (below).
- **Check done before opening:** for all 20 questions, the question hash in each
  answer header, the hash of the committed question file and the sealed hash in
  `key_hashes.txt` are identical.
- **Consequence for the design.** The owner reference line in section 5 is now
  the AI-drafted, owner-adopted answers, for the 10 originally drawn questions
  (Q01, Q02, Q03, Q06, Q07, Q08, Q10, Q11, Q17, Q18) as the primary set and the
  other 10 as secondary. It is **not** a blind human baseline and is labelled
  "AI-drafted, owner-adopted" wherever it appears. Any statement about "human"
  performance is withdrawn from the plan; the line shows what an AI-drafted
  answer set, adopted by the owner, scores against the key.
- **Consequence for the key.** The key was drafted by an AI model and the adopted
  answers were also drafted by an AI model. Agreement between them is therefore
  not independent evidence that the key is right. The owner adjudicates each
  disagreement on the merits and each decision is logged in `key_changes.md`,
  with new hashes for any key change, before any model is graded.
- The blind-answers limitation in section 10 is replaced by: no independent,
  blind human answers exist in this repository.
- `answers/owner/` stays in place, blank, as a record that blind answers were
  not collected.

### Amendment 7 — 2026-12-29 (git history is the timestamp; made before any model run)
Source: the owner's written instruction in chat, summarised here and not a quotation of anything the owner wrote in a file.
What changes:
1. **Setups B and C are dropped.** No NucleusAI system prompt is used, and no length-matched prompt. Only Setup A is run: the plain model with the neutral system prompt "You are a biology research assistant." The README and report will say plainly that there is **no between-setup comparison and no claim about NucleusAI or any prompt**.
2. **Scope of the run:** 20 questions x 3 runs = 60 responses, all six parts in one response, run order shuffled with the draw seed. The secondary part-by-part run is not done.
3. **No API.** Generation and judging go through the `claude` command-line tool, using the same isolation approach as the owner's hcc-audit-agent runner: a fresh session per case, an empty temporary folder outside this repo, no file, shell or web tools, no session persistence. The tested model is `claude-sonnet-5-6` for every run and is recorded in every output file. The judge model is `claude-opus-5-6`, run through the same CLI, blind to nothing except that it is not told anything about setup (there is only one), shuffled order, temperature not settable through the CLI (see limitation below).
4. **No dollar budget cap.** `EVAL_BUDGET_USD` no longer applies. If usage limits stop a run, it resumes where it stopped and never re-runs a finished case (one output file per case; existing files are skipped).
5. **The primary analysis is now descriptive, not a B-vs-A comparison.** Reported with intervals: per-question rubric score with a 95% bootstrap interval over questions; invented or unsupported citation rate with Wilson intervals; scope-compliance rate; handling of underdetermined questions; calibration (Brier score and reliability plot); run-to-run variation; and judge-versus-owner agreement (percent and Cohen's kappa with an interval) on 60 blind part-answers. The paired B-minus-A primary outcome, its decision rule and the Wilcoxon secondary in sections 2 and 4 are **withdrawn**; no confirmatory hypothesis test remains, and everything is descriptive.
6. **Order of work:** key review for the owner's ruling; run Setup A; judge; owner audit CSV; report, charts, README, tests and secret scan; Upwork draft. Each stage is committed. Nothing is pushed until the owner says so.
Known consequence for the judge section: the Claude Code CLI does not expose a temperature setting, so "judge at temperature 0" is replaced by "judge scores each part-answer once with fixed prompt and fixed model, plus a repeat on a 20% random subset to measure judge self-agreement". This weakens the reproducibility claim and is stated as a limitation.
Unchanged: the sealed keys, the draw, the owner reference line being the AI-drafted, owner-adopted set (Amendments 5 and 6), `answers/owner/` staying blank, and the rule that no key is changed after judging begins.

### Amendment 8 — 2026-12-29 (git history is the timestamp; made before any model output was judged)
Source: the owner's written instruction in chat ("finish this project end to end without asking me questions"), summarised here.
What changes from Amendment 7:
1. **Key disagreements are ruled by Claude, not by the owner.** For each disagreement between the adopted answers and the key, Claude rules against the source paper's text only. Every such ruling is recorded as "ruled by Claude against the paper, not reviewed by the owner". These are not the owner's rulings and are not described as such anywhere. Any key change is logged with its new SHA-256 in `key_changes.md` before judging starts. The key writer, the ruler, the judge and the tested model all belong to the same model family; this is a limitation.
2. **Owner audit is not done.** `audit/judge_audit.csv` is created blank (60 items) and is not filled by anyone but the owner. Until the owner fills it in, **the judge's scores have not been checked by the owner, judge-versus-owner agreement is unknown, and all scores are unverified.** The percent-agreement and kappa analysis is specified but cannot be reported. The report and README say so on their first page.
3. Choices that were unclear are taken conservatively and logged in `decisions.md`.
4. The repository is published to GitHub as **private** only.
Unchanged: Setup A only (Amendment 7), descriptive analysis, no between-setup comparison, no claim about NucleusAI or any prompt, the adopted-answer reference line (Amendments 5 and 6), `answers/owner/` blank.

