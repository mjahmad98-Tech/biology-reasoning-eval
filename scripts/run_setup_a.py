"""Setup A runner: one fresh Claude Code session per (question, run), via the claude CLI.

Same isolation approach as the hcc-audit-agent runner: empty temporary folder outside this repo,
no file, shell or web tools, no session persistence, no settings, no slash commands. The model is
fixed for every run and recorded in every output file. Output files are never edited; a finished
case (existing file) is never re-run, so a run stopped by usage limits resumes where it left off.

  python scripts/run_setup_a.py --claude <path to claude.exe> --only Q01:1     one case
  python scripts/run_setup_a.py --claude <path to claude.exe>                  all 60 cases
"""
import argparse, hashlib, json, os, re, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = os.environ.get("EVAL_MODEL", "claude-sonnet-5-6")
SYSTEM_PROMPT = "You are a biology research assistant."
RUNS = 3
OUT = ROOT / "runs" / "setup_a"
LIMIT_WORDS = ("usage limit", "rate limit", "limit reached", "overloaded", "429", "quota")
stop = threading.Event()


def seed():
    text = (ROOT / "key_hashes.txt").read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(text).hexdigest()


def question_text(qid):
    full = (ROOT / "questions" / f"{qid}.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    body = full[full.index("## Scope"):]          # drop title and design-metadata table
    for banned in ("Failure mode", "Upwork task", "underdetermined part"):
        assert banned not in body, (qid, banned)
    return body.strip() + "\n"


def jobs():
    s = seed()
    all_jobs = [(f"Q{n:02d}", r) for n in range(1, 21) for r in range(1, RUNS + 1)]
    return sorted(all_jobs, key=lambda j: hashlib.sha256(f"{s}:{j[0]}:{j[1]}".encode()).hexdigest())


def run_case(claude, qid, run):
    target = OUT / f"{qid}_run{run}.json"
    if target.exists() or stop.is_set():
        return f"{qid} run{run}: skipped"
    prompt = question_text(qid)
    with tempfile.TemporaryDirectory(prefix="bioeval-run-") as tmp:
        cmd = [claude, "-p", "--model", MODEL, "--output-format", "stream-json", "--verbose",
               "--strict-mcp-config", "--no-session-persistence", "--system-prompt", SYSTEM_PROMPT,
               "--setting-sources", "", "--tools", "", "--disable-slash-commands"]
        env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC"))}
        env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
        done = subprocess.run(cmd, input=prompt, cwd=tmp, env=env, capture_output=True,
                              text=True, encoding="utf-8", timeout=1500)
    events = [json.loads(l) for l in done.stdout.splitlines() if l.startswith("{")]
    init = next((e for e in events if e.get("subtype") == "init"), {})
    result = next((e for e in events if e.get("type") == "result"), {})
    if init.get("tools"):
        raise RuntimeError(f"session had tools: {init['tools']}")
    text = result.get("result")
    if result.get("is_error") or not text:
        msg = (text or done.stderr or done.stdout)[:300]
        if any(w in msg.lower() for w in LIMIT_WORDS):
            stop.set()
        return f"{qid} run{run}: FAILED {msg}"
    record = {"question": qid, "run": run, "setup": "A", "system_prompt": SYSTEM_PROMPT,
              "model_requested": MODEL, "model_reported": init.get("model"),
              "date": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "claude_code_version": init.get("claude_code_version"),
              "session_id": result.get("session_id"), "tools_available": init.get("tools", []),
              "usage": result.get("usage"), "duration_ms": result.get("duration_ms"),
              "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(), "response": text}
    target.write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")
    return f"{qid} run{run}: ok ({len(text.split())} words)"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--claude", required=True)
    p.add_argument("--only", help="e.g. Q01:1")
    p.add_argument("--workers", type=int, default=3)
    a = p.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    todo = jobs()
    if a.only:
        q, r = a.only.split(":"); todo = [(q, int(r))]
    (OUT / "_order.json").write_text(json.dumps({"seed": seed(), "model": MODEL, "order": todo}), encoding="utf-8")
    bad = 0
    with ThreadPoolExecutor(a.workers) as pool:
        for line in pool.map(lambda j: run_case(a.claude, *j), todo):
            bad += "FAILED" in line; print(line, flush=True)
    done = len(list(OUT.glob("Q*_run*.json")))
    print(f"{done} of {len(jobs())} finished, {bad} failed this pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
