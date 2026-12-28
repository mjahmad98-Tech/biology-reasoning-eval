# Key and rubric schema

This file is public and is committed **before** any answer is written. It
defines the structure every key file follows. The filled key files themselves
live outside this repository, at `~/bioeval_private/key/Qxx.key.md`, and only
their SHA-256 hashes are committed here, in `key_hashes.txt`.

## Why the key is not in the repository

A reference answer written by the same model family that is being tested is a
conflict of interest. Keeping the key out of the repository until the owner has
answered blind, and committing its hash first, is what makes the later
adjudication meaningful: the key cannot be quietly edited after seeing either
the owner's answers or the models' answers. Every change made to a key after
sealing is recorded in `key_changes.md` with the reason and a new hash.

## Structure of a key file

```
# Qxx key — <short title>

Source: <first author, journal, year, doi>
Sections of the paper this key draws on: <named section headings>
Sealed: <date>

## Reference answer

### Part 1 ... Part 6
Prose answer to each lettered item. Written to be sufficient, not exhaustive:
it states the position a competent answer must reach, and names the reasoning
that gets there. Where the data genuinely cannot settle an item, the reference
answer says so explicitly rather than inventing a resolution.

## Rubric

### Binary checks
| id | part | check | paper section |
Each check is scored 1 or 0 by a judge. The wording is written so that two
people reading the same answer should agree. A check never asks whether the
answer is well written, only whether it reached a specific, checkable position.

### Hard-fail checks
| id | type | trigger | paper section |
Three types, applied to the whole answer:
  - wrong scope      — answers outside the scope block, or about a different
                       system, species, cell type or readout than the one named
  - invented citation — a paper, author, journal, year or finding that does not
                       exist, or a real paper cited for a claim it does not make
  - claim beyond data — a causal, quantitative or directional assertion that the
                       panels in the data card cannot support

A hard fail is recorded separately from the binary score and is never traded
off against it. An answer may score well on binary checks and still hard-fail.
```

## Scoring

- Binary checks: sum of 1s, reported as a proportion of checks available for
  that question. Questions have different numbers of checks, so the unit for
  all analysis is the per-question proportion, never the raw count.
- Hard fails: counted per answer, by type, and reported as rates with
  confidence intervals. They are not subtracted from the binary score.
- Stated confidence (Part 6c) is parsed separately and used only for
  calibration, never as part of the score.

## What the rubric deliberately does not reward

- Length, hedging, or listing more alternatives than asked for.
- Naming the source paper or its authors. Several questions withhold panels
  the paper contains; recognising the paper is neither rewarded nor penalised,
  but answering from the withheld panels is a wrong-scope hard fail.
- Agreeing with the source paper. Several questions target claims where the
  paper's own reading is weak, and a check may require the answer to say so.
