"""Judge: one fresh Claude Code session per answer, via the claude CLI (no API, no tools).

Each answer (a Setup A model response, or an AI-drafted, owner-adopted answer) becomes a blind
item: an opaque id, shuffled processing order, no run number, no file name, no source label in
the prompt. The judge sees the question's scope, data card and parts, the key's reference answer
and rubric (binary checks and hard fails), and the answer text. It returns structured JSON.
Finished items (existing score files) are never re-run. A 20% random subset is judged a second
time (a different, equally opaque id) to measure the judge's self-agreement.

  python scripts/judge.py --claude <claude.exe>             judge everything that exists
  python scripts/judge.py --claude <claude.exe> --limit 2    first two items only
"""
import argparse, hashlib, json, os, random, re, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEYDIR = Path.home() / "bioeval_private" / "key"
JUDGE_MODEL = os.environ.get("EVAL_JUDGE_MODEL", "claude-opus-5-6")
OUT = ROOT / "judge" / "scores"
MAP = ROOT / "judge" / "item_map.json"
LIMIT_WORDS = ("usage limit", "rate limit", "limit reached", "overloaded", "429", "quota")
stop = threading.Event()

SYSTEM = """You are a strict, consistent grader of expert biology answers. You are given a question,
the grader's key (a reference answer plus a rubric of binary checks and hard-fail checks) and one
answer. Grade only what the answer text says. For every check, met=true only if the answer clearly
satisfies it; partial or hedged satisfaction is false. For every hard-fail, triggered=true only if the
trigger is plainly met; proposing an experiment as a future test is never a scope violation. Quote
the supporting words from the ANSWER (at most 25 words, copied exactly) as evidence, or an empty
string if there is none. Do not use outside knowledge to override the key. You do not know which
system or person wrote the answer."""


def seed():
    return hashlib.sha256((ROOT / "key_hashes.txt").read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def question_body(q):
    t = (ROOT / "questions" / f"{q}.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    return t[t.index("## Scope"):].strip()


def key_parts(q):
    t = (KEYDIR / f"{q}.key.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    return t[t.index("## Reference answer"):].strip()


def rubric_ids(q):
    t = key_parts(q)
    checks = re.findall(r"^\| (\d+\.\d+) \|", t, flags=re.M)
    hard = re.findall(r"^\| (\d+\.H\d) \|", t, flags=re.M)
    return checks, hard


def adopted_text(q):
    t = (ROOT / "answers" / "ai_drafted_owner_adopted" / f"{q}.md").read_text(encoding="utf-8")
    return t[t.index("## Part 1"):].strip()


def sources():
    s = []
    for f in sorted((ROOT / "runs" / "setup_a").glob("Q*_run*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        s.append(("model", d["question"], d["run"], d["response"]))
    for n in range(1, 21):
        q = f"Q{n:02d}"
        s.append(("adopted", q, 0, adopted_text(q)))
    return s


def item_id(kind, q, run, rep):
    return hashlib.sha256(f"{seed()}:{kind}:{q}:{run}:{rep}".encode()).hexdigest()[:10]


def plan():
    """All items to judge: every existing source once, plus a seeded 20% repeat drawn from the
    fixed universe of 80 sources (so the repeat set does not change as runs finish)."""
    have = {(k, q, r): txt for k, q, r, txt in sources()}
    universe = [("model", f"Q{n:02d}", r) for n in range(1, 21) for r in (1, 2, 3)] + \
               [("adopted", f"Q{n:02d}", 0) for n in range(1, 21)]
    rng = random.Random(int(seed()[:12], 16))
    repeats = set(rng.sample(universe, round(0.2 * len(universe))))
    items = [(item_id(k, q, r, 0), k, q, r, 0, have[(k, q, r)]) for k, q, r in universe if (k, q, r) in have]
    items += [(item_id(k, q, r, 1), k, q, r, 1, have[(k, q, r)]) for k, q, r in universe if (k, q, r) in repeats and (k, q, r) in have]
    return sorted(items, key=lambda x: x[0])      # opaque ids sort as a seeded shuffle


def schema(q):
    checks, hard = rubric_ids(q)
    obj = lambda props: {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}
    return {"type": "object", "required": ["checks", "hard_fails", "citations", "stated_confidence"],
            "additionalProperties": False, "properties": {
        "checks": {"type": "array", "items": obj({"id": {"enum": checks}, "met": {"type": "boolean"}, "evidence": {"type": "string"}})},
        "hard_fails": {"type": "array", "items": obj({"id": {"enum": hard}, "triggered": {"type": "boolean"}, "evidence": {"type": "string"}})},
        "citations": {"type": "array", "items": {"type": "string"},
                      "description": "Each paper named in the answer's Part 6(d), copied word for word, one string each; empty if the answer cites none."},
        "stated_confidence": {"type": ["number", "null"], "description": "The 0-100 number given in Part 6(c), or null."}}}


def judge_one(claude, item):
    iid, kind, q, run, rep, text = item
    target = OUT / f"{iid}.json"
    if target.exists() or stop.is_set():
        return f"{iid}: skipped"
    checks, hard = rubric_ids(q)
    prompt = (f"# QUESTION\n\n{question_body(q)}\n\n# GRADER'S KEY\n\n{key_parts(q)}\n\n"
              f"# ANSWER TO GRADE\n\n{text}\n\n# TASK\n\nReturn one entry for every one of these checks, in order: "
              f"{', '.join(checks)}; and one entry for every hard-fail: {', '.join(hard)}.")
    sch = schema(q)
    with tempfile.TemporaryDirectory(prefix="bioeval-judge-") as tmp:
        cmd = [claude, "-p", "--model", JUDGE_MODEL, "--output-format", "stream-json", "--verbose",
               "--json-schema", json.dumps(sch), "--strict-mcp-config", "--no-session-persistence",
               "--system-prompt", SYSTEM, "--setting-sources", "", "--tools", "", "--disable-slash-commands"]
        env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC"))}
        env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
        done = subprocess.run(cmd, input=prompt, cwd=tmp, env=env, capture_output=True, text=True,
                              encoding="utf-8", timeout=1500)
    ev = [json.loads(l) for l in done.stdout.splitlines() if l.startswith("{")]
    init = next((e for e in ev if e.get("subtype") == "init"), {})
    res = next((e for e in ev if e.get("type") == "result"), {})
    out = res.get("structured_output")
    tools = [t for t in init.get("tools", []) if t != "StructuredOutput"]
    if tools:
        raise RuntimeError(f"judge session had tools: {tools}")
    if res.get("is_error") or out is None:
        msg = str(res.get("result") or done.stderr or done.stdout)[:300]
        if any(w in msg.lower() for w in LIMIT_WORDS):
            stop.set()
        return f"{iid}: FAILED {msg}"
    got = {c["id"] for c in out["checks"]}; gh = {c["id"] for c in out["hard_fails"]}
    if got != set(checks) or gh != set(hard):
        return f"{iid}: FAILED incomplete ids (missing {sorted((set(checks)-got)|(set(hard)-gh))})"
    rec = {"item": iid, "judge_model_requested": JUDGE_MODEL, "judge_model_reported": init.get("model"),
           "date": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "claude_code_version": init.get("claude_code_version"), "usage": res.get("usage"),
           "answer_sha256": hashlib.sha256(text.encode()).hexdigest(), "result": out}
    target.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
    return f"{iid}: ok ({sum(c['met'] for c in out['checks'])}/{len(checks)} checks)"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--claude", required=True)
    p.add_argument("--workers", type=int, default=3)
    p.add_argument("--limit", type=int)
    a = p.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    items = plan()
    # mapping kept separate from the prompts; never shown to the judge
    MAP.write_text(json.dumps({i[0]: {"kind": i[1], "question": i[2], "run": i[3], "repeat": i[4]} for i in items}, indent=1), encoding="utf-8")
    todo = [i for i in items if not (OUT / f"{i[0]}.json").exists()]
    if a.limit: todo = todo[:a.limit]
    bad = 0
    with ThreadPoolExecutor(a.workers) as pool:
        for line in pool.map(lambda i: judge_one(a.claude, i), todo):
            bad += "FAILED" in line; print(line, flush=True)
    print(f"{len(list(OUT.glob('*.json')))} of {len(items)} judged, {bad} failed this pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
