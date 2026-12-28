"""Scan every file git would commit for anything that looks like a credential.

Usage: python -I scripts/secret_scan.py
Exit code 1 if anything is found, so it can gate a commit.
"""
import re
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

PATTERNS = [
    ("anthropic key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{10,}")),
    ("openai key", re.compile(r"\bsk-[A-Za-z0-9]{32,}")),
    ("aws key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}")),
    ("generic assignment", re.compile(
        r"(?i)\b(api[_-]?key|secret|token|password|passwd)\b\s*[:=]\s*['\"][^'\"\s]{12,}['\"]")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
# Lines that only name an environment variable are fine.
ALLOW = re.compile(r"(?i)(os\.environ|getenv|ANTHROPIC_API_KEY\b\s*$|EVAL_BUDGET_USD|\.env\b)")


def tracked_files():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"],
                         capture_output=True, text=True, check=True).stdout
    return [p for p in out.splitlines() if p]


def main():
    hits = []
    for path in tracked_files():
        try:
            text = open(path, encoding="utf-8", errors="replace").read()
        except (IsADirectoryError, PermissionError, OSError):
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            if ALLOW.search(line):
                continue
            for name, pat in PATTERNS:
                if pat.search(line):
                    hits.append(f"{path}:{lineno}: {name}")
    if hits:
        print("SECRET SCAN FAILED")
        for h in hits:
            print("  " + h)
        return 1
    print(f"secret scan clean ({len(tracked_files())} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
