# Key changes

The key files are private and sealed by `key_hashes.txt`. This file is the only
sanctioned way to change one after sealing. A key whose hash no longer matches
the seal fails `scripts/seal_keys.py --verify` unless its **new** hash is listed
below.

Each row: date, question, what changed, why, who decided, the new SHA-256.

| date | question | change | reason | decided by | new SHA-256 |
|---|---|---|---|---|---|
| | | | | | |

## Sealed state

- Sealed 2026-12-29. No changes since sealing.
- Keys drafted by Claude Opus 5 (`claude-opus-5`) in a single drafting session.
  Hashing, draw scripts, tests and the analysis plan written by a Claude Sonnet
  model in the same session.
- No key has been read by the owner at the time of sealing.

## Known exposure

The key text was written through a tool call in the drafting conversation, so it
exists in that session's transcript. The hash proves the key was not altered
after the owner's blind answers. It cannot prove the owner did not read the
transcript. The owner answers the 10 drawn questions in a fresh session and
confirms in each answer file that no key or reference answer was seen.

## Owner-versus-key disagreements (filled after the owner's blind answers)

For each of the 10 blind questions, any place the owner's answer disagrees with
the key is listed here, with the owner's decision on which is right, before any
model is graded.

### Q01 — reviewed 2026-12-29
Answer set: AI-drafted, owner-adopted. Key unchanged; owner ruled to keep it.
- Disagreement 1 (check 1.9): the answer says the card does not establish whether total RPB1 changes. Panel 4 states total Pol II rises when the mutant is degraded. Owner ruling: key stands.
- Disagreement 2 (check 1.25): the answer omits that every comparison uses the dead allele's presence, never its absence. Owner ruling: key stands.
- Borderline (check 1.4): expected phosphatase-treatment result given for phospho vs non-phospho bands, not for every identity. No ruling needed.
- Proposed reword of hard-fail 1.H1 was offered and declined. No hash change.

