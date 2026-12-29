# Biology Reasoning Evaluation

*Can an AI model read biology data, spot alternative explanations, and say what it cannot conclude?*

## Summary

1. 20 six-part questions, each built on a recent open-access paper and described in words (a "data card"), each with a rubric of binary checks that was sealed by SHA-256 hash before any model ran.
2. One tested model (`claude-sonnet-5-6`, plain neutral system prompt) answered every question three times; one AI judge (`claude-opus-5-6`) scored the 60 answers against the rubric. Results are descriptive, with intervals, in [REPORT.md](REPORT.md).
3. **The judge's scores have not been checked by the owner, so judge-versus-owner agreement is unknown and every score is unverified.** There is no between-setup comparison, and nothing here is a claim about NucleusAI or any prompt.

## What the AI did and what the owner did

This is the plain account. Dates are from `git log`; the table is a summary and git is the record.

| item | who | when (git) |
|---|---|---|
| Choosing the 20 papers, verifying them, writing the 20 questions | AI model (Claude) | `cf94e7d`, `696de35`, 2026-12-29 |
| Drafting the private keys and rubrics, sealing their hashes | AI model | `d4636dc`, 2026-12-29 |
| Drawing which 10 questions were the owner's primary set (seeded) | code, run by the AI | `f22b259` |
| Analysis plan and its eight dated amendments | AI model, on the owner's instructions | `analysis_plan.md` |
| All code, tests, runner, judge, charts, report | AI model | see `git log` |
| **Answers to the 20 questions (`answers/ai_drafted_owner_adopted/`)** | **AI-drafted; the owner reviewed and adopted them** | imported `a48d72e` |
| Blind human answers (`answers/owner/`) | **nobody; these files are blank** | - |
| Reading each key against the adopted answers | AI model presented each comparison; the owner replied "keep key" for Q01-Q06 and set a standing "keep all keys" for the rest | `ac94567`...`6978b81` |
| **Rulings on key disagreements, and 18 key edits before judging** | **Claude, against the paper text. Not reviewed by the owner.** | `558c101`, `key_changes.md` |
| Setup A generation (60 answers) and judging | AI models through the Claude Code CLI | `runs/`, `judge/` |
| Audit of the judge's scores | **the owner - not done.** Blank template only | `audit/judge_audit.csv` |
| Upwork portfolio text | AI-drafted file, **not posted** | `upwork/` |

### The AI-drafted, owner-adopted answers

The owner states that the answers are his own work and that he checked them independently (his words are quoted in `analysis_plan.md`, Amendment 4). He chose the label "AI-drafted, owner-adopted": he reviewed the answers and stands behind them (Amendment 5). The file the answers came from says it is a working draft and "not a claim that the answers were written independently or without assistance." This repository cannot verify either statement, so both are reported and not reconciled. The repository does not record which tool produced the drafts or what the owner edited. The arm is therefore never described as a blind human baseline, and it is used only as a reference line.

### What the key rulings are and are not

The owner asked for the project to be finished without further questions, so disagreements between the key and the adopted answers were ruled by Claude using only the papers' text. In 18 keys the "wrong scope" hard-fail wording was clarified, and in Q02, Q05, Q06 and Q09 a citation hint, a scope note or a check was corrected from the paper. Every change and its new SHA-256 is in `key_changes.md`, labelled "ruled by Claude against the paper, not reviewed by the owner". They are not the owner's rulings.

## Limitations

Single tested model. The question writer, key writer, key rulings, tested model and judge are all Claude models, so shared blind spots would not show as disagreement. Only 20 questions, described in text rather than figures. The judge is unaudited and the CLI does not allow temperature 0, so only self-agreement is measured. No human baseline. Model versions change. Details are in [REPORT.md](REPORT.md).

## Reproduce

Needs Python 3.11+, the `claude` command-line tool logged in, and `numpy` and `matplotlib`. The private keys are not in the repository; their hashes are in `key_hashes.txt` and `key_changes.md`, so the judge step cannot be repeated without them.

```
python scripts/run_setup_a.py --claude <path to claude.exe>    # 60 answers, skips finished ones
python scripts/judge.py --claude <path to claude.exe>          # needs the private keys
python scripts/check_citations.py
python scripts/analyze.py
python scripts/make_report.py
python -m unittest discover tests
```

## Which Upwork task types this mirrors

| Upwork task | where it shows up |
|---|---|
| Write hard biology questions with a data card | `questions/` |
| Grade a model answer against a rubric | `judge/`, `key_schema.md` |
| Find the reasoning flaw in an answer | part 2 and 4 of every question; the judge's check evidence |
| Spot hallucinated or unsupported citations | Part 6(d) of every question; `scripts/check_citations.py` |
| Write an expert rationale | the "alternative explanations" and "decisive experiment" parts |
| Say what the data cannot conclude | the underdetermined part in every question |

## What I would do next

Fill in the 60-item audit (`audit/judge_audit.csv`) and report agreement and kappa; write the 20 blind human answers; try a second judge from a different model family; add figure-based questions; test a second tested model.

## Licence

Code and text are MIT (see `LICENSE`). The papers belong to their authors and publishers; this repository holds no figures and no pasted paper text, and links to the papers (`papers.csv`).
