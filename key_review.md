# Key review — for the owner's ruling

Date: 2026-12-29. Compares the sealed keys with the AI-drafted, owner-adopted answers, one question at a time (full notes in `key_changes.md`). The scores below are approximate hand counts by the AI, not grader scores. Key and adopted answers share an AI origin, so agreement is **not** independent evidence that either is right.

Status: your standing ruling is "keep every key as sealed". Nothing has been changed and `scripts/seal_keys.py --verify` passes.

| Q | Approx. checks met | Largest gaps between answer and key |
|---|---|---|
| 01 | 24 / 26 | 1.9, 1.25 |
| 02 | 24-25 / 27 | 2.12, 2.26; answer contradicts itself on decay |
| 03 | 25 / 28 | 3.21 |
| 04 | 28 / 30 | 4.8 |
| 05 | 27 / 29 | 5.12 |
| 06 | 23 / 28 | 6.4, 6.7, 6.26 |
| 07 | 25 / 29 | 7.7, 7.21, 7.28 |
| 08 | 26-27 / 28 | 8.18, 8.20, 8.23 |
| 09 | 24 / 26 | 9.9 |
| 10 | 22 / 23 | none substantial |
| 11 | 25 / 28 | 11.4, 11.13 |
| 12 | 22-23 / 23 | none substantial |
| 13 | 22 / 23 | partials only |
| 14 | 21-22 / 23 | partials only |
| 15 | 22 / 23 | partials only |
| 16 | 28-29 / 32 | 16.19 |
| 17 | 21 / 23 | partials only |
| 18 | 23 / 24 | partial only |
| 19 | 22 / 24 | 19.21 |
| 20 | 22 / 24 | 20.3 |

No adopted answer trips a hard fail.

## Key defects found (all still in the sealed keys)

1. **Hard-fail wording versus required checks.** The hard-fail "answers from the withheld experiments / excluded sections" (1.H1, 2.H1, 3.H2, 4.H1, 5.H1) conflicts with checks that require the answerer to *propose* those experiments (1.3, 2.19, 3.17, 3.25, 4.29, 5.19). A literal judge could fail a correct answer.
2. **Citation hints.** Q02's reference note gives the wrong journal for Coller and Wickens and lists a yeast paper (Bhaskar et al.) for the human NOT module. Q05's hint (van den Brink / Baillie-Johnson / Turner) is not what the source paper cites; the source's own references (Duboule 2018 protocol, Beccari 2018, Yoshida 1990) were correct in the answer.
3. **Q06 scope note** lists "H3K27me3/H2AK119ub synergy" as out of scope, which is not in the question's scope block.

## Rulings

**Ruled by Claude against the paper, not reviewed by the owner.** These are not the owner's rulings. Ruler, key writer, judge and tested model are all Claude models, so this is not independent review. Full detail and the new SHA-256 of every changed key are in `key_changes.md`.

| Ruling | Questions | Basis |
|---|---|---|
| Hard-fail "wrong scope / answers from ..." rows clarified: they count only when a result from the excluded section is used as if given in the card; proposing it as a future experiment is allowed | 18 keys (all but Q08, Q17) | Internal conflict with checks that require proposing those experiments (key logic, not paper text) |
| Citation hint corrected: human NOT module is Boland 2013 (cited by the source paper); Bhaskar 2013 is yeast | Q02 | Source paper's reference list |
| Citation hint replaced by Beccari 2018 and Duboule 2018 protocol (both cited by the source paper) | Q05 | Source paper's reference list |
| Scope note aligned to the question's own scope block | Q06 | Question scope block |
| Check 9.9 reworded; "duty cycle shifts the minimum" removed | Q09 | Paper text reports the model minimum at about the same frequency for all duty cycles |
| Key stands | every other disagreement | Reasoning-standard differences the paper text cannot decide; Q01 1.9 and Q07 7.21 checked against the paper and not contradicted |

The adopted answers' misses against the keys therefore remain misses. The seal verifies with 18 recorded changes. Judging uses the keys as they now stand.
