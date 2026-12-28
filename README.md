# Biology Reasoning Evaluation

*Can AI read data, spot alternative explanations and say what it cannot conclude?*

**Status: work in progress. Nothing here has been run on a model yet. This is
the provenance section only; the full README is written at the final stage.**

## Who did what

| item | who | status |
|---|---|---|
| 20 questions, 6 parts each | drafted by an AI model (Claude), from 20 open-access papers | done, 2026-12-29 |
| Draft key and rubric (private, sealed by SHA-256) | drafted by an AI model | done, sealed, unread by the owner |
| Code, tests, analysis plan | written by an AI model | done / in progress |
| Judge scoring (later) | an AI model | not started |
| AI-drafted answers to all 20 questions, reviewed and adopted by the owner (`answers/ai_drafted_owner_adopted/`) | an AI model drafted; the owner reviewed and adopted | done, exploratory arm |
| Blind answers to all 20 questions (`answers/owner/`) | the owner | **not yet written** |
| Adjudication of the key | the owner | not started; only after all 20 answers are committed |
| Audit of judge scores | the owner | not started |

Dates come from git history (`git log`), not from this table.

## The AI-drafted, owner-adopted answers

`answers/ai_drafted_owner_adopted/` holds answers to all 20 questions. They are
a separate, exploratory arm and are not the owner's blind answers.

- **The owner states** that the answers are his own work and that he has
  independently checked them (his words are quoted in `analysis_plan.md`,
  Amendment 4). He has chosen the label "AI-drafted, owner-adopted": he reviewed
  the answers and stands behind them as his position (Amendment 5).
- **The file itself states** that it is a working draft and "not a claim that the
  answers were written independently or without assistance."
- This repository cannot verify either statement, and the two are reported side
  by side rather than reconciled. Which tool produced the draft, with what
  prompt, and what the owner edited are not recorded.
- Because of that, the arm is never pooled with the owner's blind answers.

## Pre-registration

`key_hashes.txt` seals the question set and the 20 private keys.
`analysis_plan.md` fixes the primary outcome and decision rule before any model
is run. `git log` shows the order of events.
