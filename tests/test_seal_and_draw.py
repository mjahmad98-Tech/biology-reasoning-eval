"""Tests for key sealing and the seeded draw. Run: python -m unittest discover tests"""
import pathlib
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import draw_owner_questions as draw  # noqa: E402
import seal_keys as seal  # noqa: E402


class HashNormalisation(unittest.TestCase):
    def test_crlf_and_lf_hash_the_same(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = pathlib.Path(d, "a"), pathlib.Path(d, "b")
            a.write_bytes(b"line one\r\nline two\r\n")
            b.write_bytes(b"line one\nline two\n")
            self.assertEqual(seal.sha256_normalised(a), seal.sha256_normalised(b))

    def test_content_change_changes_hash(self):
        with tempfile.TemporaryDirectory() as d:
            a = pathlib.Path(d, "a")
            a.write_bytes(b"alpha\n")
            h1 = seal.sha256_normalised(a)
            a.write_bytes(b"alpha!\n")
            self.assertNotEqual(h1, seal.sha256_normalised(a))


class Draw(unittest.TestCase):
    def test_split_is_10_and_10_and_disjoint(self):
        blind, adj = draw.draw("ab" * 32)
        self.assertEqual(len(blind), 10)
        self.assertEqual(len(adj), 10)
        self.assertFalse(set(blind) & set(adj))
        self.assertEqual(set(blind) | set(adj), set(draw.qids()))

    def test_same_seed_same_draw(self):
        self.assertEqual(draw.draw("cd" * 32), draw.draw("cd" * 32))

    def test_draw_independent_of_input_order(self):
        ids = draw.qids()
        self.assertEqual(draw.draw("ef" * 32, ids), draw.draw("ef" * 32, list(reversed(ids))))

    def test_different_seeds_differ(self):
        draws = {tuple(draw.draw(f"{i:064x}")[0]) for i in range(20)}
        self.assertGreater(len(draws), 1)

    def test_seed_ignores_line_endings(self):
        self.assertEqual(draw.seed_from(b"x\r\ny\r\n"), draw.seed_from(b"x\ny\n"))

    def test_parts_parsed_from_question(self):
        md = "### Part 1 — Define and scope\ntext\n### Part 2 — Read the data\n"
        self.assertEqual(draw.parts_of(md), ["Part 1 — Define and scope", "Part 2 — Read the data"])


class Verify(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        (self.tmp / "questions").mkdir()
        (self.tmp / "key").mkdir()
        for q in seal.qids():
            (self.tmp / "questions" / f"{q}.md").write_text(f"question {q}\n", encoding="utf-8")
            (self.tmp / "key" / f"{q}.key.md").write_text(f"key {q}\n", encoding="utf-8")
        (self.tmp / "key_schema.md").write_text("schema\n", encoding="utf-8")
        self.hashes = self.tmp / "key_hashes.txt"
        self.changes = self.tmp / "key_changes.md"
        self.hashes.write_text(
            seal.render(seal.key_hashes(self.tmp / "key"), seal.question_hashes(self.tmp),
                        seal.sha256_normalised(self.tmp / "key_schema.md")),
            encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_verify(self):
        return seal.verify(self.tmp / "key", self.tmp, self.hashes, self.changes)

    def test_intact_seal_passes(self):
        problems, changed = self.run_verify()
        self.assertEqual((problems, changed), ([], []))

    def test_edited_key_fails_when_unrecorded(self):
        (self.tmp / "key" / "Q05.key.md").write_text("tampered\n", encoding="utf-8")
        problems, _ = self.run_verify()
        self.assertTrue(any("Q05" in p for p in problems))

    def test_edited_key_passes_when_recorded(self):
        p = self.tmp / "key" / "Q05.key.md"
        p.write_text("legitimately corrected\n", encoding="utf-8")
        self.changes.write_text(f"| Q05 | typo | {seal.sha256_normalised(p)} |\n", encoding="utf-8")
        problems, changed = self.run_verify()
        self.assertEqual(problems, [])
        self.assertEqual(changed, ["Q05"])

    def test_edited_question_fails(self):
        (self.tmp / "questions" / "Q02.md").write_text("changed\n", encoding="utf-8")
        problems, _ = self.run_verify()
        self.assertTrue(any("Q02" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
