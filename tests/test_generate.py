"""Generator tests: deterministic, correct outputs, empty registry valid."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_lint import ROOT, make_repo  # noqa: E402
import generate  # noqa: E402


class Generator(unittest.TestCase):
    def test_deterministic_and_idempotent(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            self.assertEqual(generate.generate(root), generate.generate(root))
            self.assertEqual(generate.main(["--root", str(root), "--check"]), 0)

    def test_feed_values_from_frontmatter(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            latest = json.loads((root / "feed/latest.json").read_text())
            self.assertEqual(latest["schema_version"], 1)
            self.assertEqual(latest["last_run"], "2027-01-04")
            self.assertEqual(latest["last_changed"], "2027-01-11")
            self.assertEqual(latest["next_expected"], "2027-01-11")
            self.assertEqual(latest["counts"]["current"], 1)
            self.assertEqual(latest["counts"]["retired"], 1)
            self.assertEqual(latest["counts"]["tests_in_progress"], 1)
            fj = json.loads((root / "feed/findings.json").read_text())
            self.assertEqual([f["id"] for f in fj["findings"]], ["F-0001"])
            self.assertEqual(fj["findings"][0]["tests_in_progress"][0]["id"], "X-0001")
            ch = json.loads((root / "feed/changes.json").read_text())["changes"]
            self.assertEqual([(c["type"], c["id"]) for c in ch],
                             [("added", "F-0002"), ("added", "F-0001"), ("retired", "F-0002"), ("amended", "F-0001")])
            retired = next(c for c in ch if c["type"] == "retired")
            self.assertEqual(retired["superseded_by"], ["F-0001"])
            self.assertTrue(retired["reason"])

    def test_banners_and_indexes(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            f1 = (root / "findings/F-0001-example-spec-first.md").read_text()
            f2 = (root / "findings/F-0002-example-old-technique.md").read_text()
            self.assertIn("Test in progress", f1)
            self.assertIn("**Retired** on 2027-01-04", f2)
            readme = (root / "README.md").read_text()
            self.assertIn("test in progress", readme)
            self.assertIn("quadrantChart", readme)
            self.assertIn("DISCLAIMER.md", readme)
            self.assertIn("F-0002", (root / "RETIRED.md").read_text())
            for name in ("llms.txt", "FOR-AGENTS.md"):
                self.assertIn("DISCLAIMER.md", (root / name).read_text())

    def test_not_rechecked_badge_after_review_by(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            p = root / "findings/F-0001-example-spec-first.md"
            p.write_text(p.read_text().replace("review_by: 2027-05-01", "review_by: 2026-12-01"))
            generate.main(["--root", str(root)])
            self.assertIn("Not re-checked since 2027-01-04", p.read_text())

    def test_empty_registry_is_valid(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            for d in ("findings", "sources", "log", "ontology", "experiments", "briefs", "topics", "feed"):
                (root / d).mkdir()
            shutil.copy(ROOT / "ontology/vocabulary.yml", root / "ontology/vocabulary.yml")
            for n in ("sources.jsonl", "claims.jsonl"):
                (root / "sources" / n).write_text("")
            (root / "log/run-log.md").write_text("# Run log\n\nNone yet.\n")
            out = generate.generate(root)
            self.assertIn("No findings are published yet", out["README.md"])
            self.assertEqual(json.loads(out["feed/findings.json"])["findings"], [])
            self.assertIsNone(json.loads(out["feed/latest.json"])["last_run"])

    def test_cli_check_passes_on_repo(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/generate.py"), "--check"], capture_output=True)
        self.assertEqual(r.returncode, 0, r.stdout)


if __name__ == "__main__":
    unittest.main()
