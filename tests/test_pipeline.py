import hashlib, json, subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import judge as J
import make_audit_csv as A
import check_overlap as O


class Pipeline(unittest.TestCase):
    def test_item_ids_are_deterministic_and_opaque(self):
        a = J.item_id("model", "Q01", 1, 0)
        self.assertEqual(a, J.item_id("model", "Q01", 1, 0))
        self.assertNotEqual(a, J.item_id("model", "Q01", 2, 0))
        self.assertNotIn("Q01", a)

    def test_repeat_set_is_stable_across_partial_runs(self):
        # the repeat draw uses a fixed universe of 80 sources, so it must not depend on which files exist
        p = J.plan()
        reps = {(i[1], i[2], i[3]) for i in p if i[4] == 1}
        self.assertLessEqual(len(reps), 16)

    def test_part_splitter(self):
        t = "## Part 1 — A\nfoo\n\n**Part 2** bar\n\n### Part 3\nbaz"
        d = A.split_parts(t)
        self.assertEqual(sorted(d), [1, 2, 3])
        self.assertTrue(d[2].startswith("**Part 2**"))

    def test_setup_a_prompt_has_no_design_metadata(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import run_setup_a as R
        for n in range(1, 21):
            body = R.question_text(f"Q{n:02d}")
            for bad in ("Failure mode", "Upwork task", "Source paper", "underdetermined"):
                self.assertNotIn(bad, body)
            self.assertTrue(body.startswith("## Scope"))

    def test_runs_record_model_and_no_tools(self):
        files = sorted((ROOT / "runs" / "setup_a").glob("Q*_run*.json"))
        for f in files:
            d = json.loads(f.read_text(encoding="utf-8"))
            self.assertEqual(d["model_requested"], "claude-sonnet-5-6")
            self.assertEqual(d["tools_available"], [])
            self.assertEqual(d["system_prompt"], "You are a biology research assistant.")

    def test_twelve_word_overlap_questions_answers_and_runs(self):
        ft = sorted((ROOT / "papers" / "fulltext").glob("*.txt"))
        if not ft:
            self.skipTest("publisher full texts are gitignored; run scripts/fetch_fulltext.py first")
        papers = [O.shingles(O.words(p.read_text(encoding="utf-8")), 12) for p in ft]
        texts = [p.read_text(encoding="utf-8") for p in (ROOT / "questions").glob("Q*.md")]
        texts += [p.read_text(encoding="utf-8") for p in (ROOT / "answers" / "ai_drafted_owner_adopted").glob("Q*.md")]
        texts += [json.loads(p.read_text(encoding="utf-8"))["response"] for p in (ROOT / "runs" / "setup_a").glob("Q*_run*.json")]
        for t in texts:
            s = O.shingles(O.words(t), 12)
            for ps in papers:
                self.assertFalse(s & ps)

    def test_secret_scan_clean(self):
        r = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "secret_scan.py")], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
