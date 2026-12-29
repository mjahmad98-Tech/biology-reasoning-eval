# decisions.md — unclear choices, taken conservatively

Date: 2026-12-29. The owner asked for the project to be finished without questions; where the brief or earlier instructions were unclear, the more conservative option was taken and is listed here.

1. **Runner output location and format.** One JSON file per (question, run) under `runs/setup_a/`, never edited, skipped if present. The brief said `runs/*.jsonl`; one file per case makes "never re-run a finished case" exact.
2. **What the tested model sees.** Only the question's Scope, Data card and Parts sections. The title and the design-metadata table (area, source paper, failure mode targeted, Upwork task) are removed so the prompt does not reveal what the question was built to catch.
3. **Judge temperature.** The Claude Code CLI has no temperature setting, so "temperature 0" cannot be promised. The judge sees each answer once; a 20% random repeat measures its self-agreement. Stated as a limitation.
4. **Key rulings.** Claude rules only where the paper text can decide. Where a disagreement is about reasoning standard rather than a paper fact, the sealed key stands. Where a key's wording is internally inconsistent (hard-fail versus required check) or its citation hint disagrees with the source paper's own references, the key is corrected minimally and the new hash logged.
5. **Judge blindness.** The judge sees the question's data card and parts, the key, and one answer at a time in shuffled order, with no run number or file name. There is only one setup, so there is no setup to hide.
6. **Owner audit.** Blank CSV only. No audit values are invented or pre-filled, and no agreement statistic is computed.
7. **Publishing.** Private repository only, nothing made public, no Upwork posting. The Upwork description is written to a file.
8. **Usage limits.** If the CLI hits a limit the run stops and resumes later; finished cases are never re-run.
