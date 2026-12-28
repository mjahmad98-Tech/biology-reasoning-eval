#!/usr/bin/env python3
"""Seal and verify the private key files by SHA-256.

The key files live OUTSIDE the repository (default ~/bioeval_private/key/,
override with BIOEVAL_KEY_DIR). This script never prints key contents, only
hashes. Line endings are normalised to LF before hashing so a hash is the same
on Windows, macOS and Linux.

    python -I scripts/seal_keys.py            write key_hashes.txt
    python -I scripts/seal_keys.py --verify   compare keys and questions to it

A key that no longer matches its sealed hash fails verification unless its
current hash has been recorded in key_changes.md (the only sanctioned way to
change a key after sealing).
"""
import hashlib
import os
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
KEY_DIR = pathlib.Path(
    os.environ.get("BIOEVAL_KEY_DIR", pathlib.Path.home() / "bioeval_private" / "key")
)
HASH_FILE = REPO / "key_hashes.txt"
CHANGES_FILE = REPO / "key_changes.md"
N_QUESTIONS = 20


def sha256_normalised(path: pathlib.Path) -> str:
    data = pathlib.Path(path).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def qids():
    return [f"Q{i:02d}" for i in range(1, N_QUESTIONS + 1)]


def question_hashes(repo: pathlib.Path = REPO) -> dict:
    return {q: sha256_normalised(repo / "questions" / f"{q}.md") for q in qids()}


def key_hashes(key_dir: pathlib.Path = KEY_DIR) -> dict:
    out = {}
    for q in qids():
        p = key_dir / f"{q}.key.md"
        if not p.exists():
            raise SystemExit(f"missing key file for {q} in {key_dir}")
        out[q] = sha256_normalised(p)
    return out


def question_set_hash(qh: dict) -> str:
    lines = "".join(f"{qh[q]}  questions/{q}.md\n" for q in sorted(qh))
    return hashlib.sha256(lines.encode("utf-8")).hexdigest()


def render(kh: dict, qh: dict, schema_hash: str) -> str:
    out = [
        "# SHA-256 seal. Line endings normalised to LF before hashing.",
        "# Key files are private and are not in this repository.",
        f"{question_set_hash(qh)}  question_set",
        f"{schema_hash}  key_schema.md",
        "",
        "# questions",
    ]
    out += [f"{qh[q]}  questions/{q}.md" for q in sorted(qh)]
    out += ["", "# keys (private files, hashes only)"]
    out += [f"{kh[q]}  key/{q}.key.md" for q in sorted(kh)]
    return "\n".join(out) + "\n"


def parse_hash_file(text: str) -> dict:
    sealed = {}
    for line in text.splitlines():
        if not line or line.startswith("#"):
            continue
        h, _, name = line.partition("  ")
        sealed[name.strip()] = h.strip()
    return sealed


def recorded_changes(text: str) -> set:
    return set(re.findall(r"\b[0-9a-f]{64}\b", text))


def verify(key_dir=KEY_DIR, repo=REPO, hash_file=HASH_FILE, changes_file=CHANGES_FILE):
    sealed = parse_hash_file(hash_file.read_text(encoding="utf-8"))
    changes = recorded_changes(changes_file.read_text(encoding="utf-8")) if changes_file.exists() else set()
    problems = []
    qh = question_hashes(repo)
    for q in qids():
        if qh[q] != sealed.get(f"questions/{q}.md"):
            problems.append(f"{q} question file differs from the seal")
    if question_set_hash(qh) != sealed.get("question_set"):
        problems.append("question set hash differs from the seal")
    if sha256_normalised(repo / "key_schema.md") != sealed.get("key_schema.md"):
        problems.append("key_schema.md differs from the seal")
    kh = key_hashes(key_dir)
    changed = []
    for q in qids():
        if kh[q] != sealed.get(f"key/{q}.key.md"):
            if kh[q] in changes:
                changed.append(q)
            else:
                problems.append(f"{q} key differs from the seal and the change is not recorded")
    return problems, changed


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if "--verify" in argv:
        problems, changed = verify()
        for q in changed:
            print(f"{q}: changed since sealing, change recorded in key_changes.md")
        if problems:
            for p in problems:
                print("FAIL", p)
            return 1
        print(f"seal intact: {N_QUESTIONS} questions, {N_QUESTIONS} keys"
              + (f" ({len(changed)} recorded change(s))" if changed else ""))
        return 0
    if HASH_FILE.exists():
        print("key_hashes.txt already exists; the seal is written once. "
              "Record later changes in key_changes.md instead.")
        return 1
    schema_hash = sha256_normalised(REPO / "key_schema.md")
    HASH_FILE.write_text(render(key_hashes(), question_hashes(), schema_hash),
                         encoding="utf-8", newline="\n")
    print(f"wrote {HASH_FILE.name}: question set {question_set_hash(question_hashes())[:16]}...")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
