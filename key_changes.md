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
