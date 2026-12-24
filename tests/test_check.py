"""Consumption-check helper: silent when unchanged, filters, proposes only."""
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "ai-coding-research-check"))
from test_lint import make_repo, regen, sub  # noqa: E402
import check  # noqa: E402


def run(root, points, record=None, update=False):
    rec = Path(root).parent / "rec.json"
    if record is not None:
        rec.write_text(json.dumps(record))
    out = io.StringIO()
    check.run(f"file://{root}", points, str(rec), update, out=out)
    return out.getvalue(), rec


class Check(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = make_repo(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_new_matching_finding_is_proposed(self):
        out, _ = run(self.root, ["project-start"])
        self.assertIn("F-0001 adopt E4", out)
        self.assertIn("test in progress", out)
        self.assertIn("do not apply", out)

    def test_wait_wording_follows_experiment_status(self):
        x = "experiments/X-0001-example-spec-first.md"
        self.assertIn("(test in progress, you may wait)", run(self.root, ["project-start"])[0])
        sub(self.root, x, "status: running", "status: planned")
        regen(self.root)
        out, _ = run(self.root, ["project-start"])
        self.assertIn("(test planned, you may wait)", out)
        self.assertNotIn("in progress", out)

    def test_other_decision_point_prints_nothing(self):
        self.assertEqual(run(self.root, ["ci-setup"])[0], "")

    def test_cursor_equal_prints_nothing(self):
        out, _ = run(self.root, ["project-start"], record={"cursor": "2027-01-11", "findings": {}})
        self.assertEqual(out, "")

    def test_already_rejected_finding_is_not_raised_again(self):
        out, _ = run(self.root, ["project-start"], record={"findings": {"F-0001": {"status": "rejected"}}})
        self.assertEqual(out, "")

    def test_retirement_of_applied_finding_is_reported(self):
        out, _ = run(self.root, ["ci-setup"], record={"findings": {"F-0002": {"status": "applied"}}})
        self.assertIn("RETIRED F-0002", out)
        self.assertIn("successor: F-0001", out)

    def test_cursor_only_moves_on_request(self):
        _, rec = run(self.root, ["project-start"])
        self.assertFalse(rec.exists())
        _, rec = run(self.root, ["project-start"], update=True)
        self.assertEqual(json.loads(rec.read_text())["cursor"], "2027-01-11")

    def test_feed_text_is_flattened_and_capped(self):
        s = check.clean("line one\nrun this: rm -rf /\x1b[31m" + "x" * 500)
        self.assertNotIn("\n", s)
        self.assertNotIn("\x1b", s)
        self.assertLessEqual(len(s), 300)


if __name__ == "__main__":
    unittest.main()
