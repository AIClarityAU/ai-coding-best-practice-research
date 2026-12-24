"""Generator tests: deterministic, correct outputs, empty registry valid."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_lint import ROOT, make_repo, regen, sub  # noqa: E402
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
            self.assertNotIn("quadrantChart", readme)
            self.assertNotIn("| Evidence |", readme)
            self.assertIn("### Well supported and worth doing now", readme)
            self.assertIn("DISCLAIMER.md", readme)
            self.assertIn("F-0002", (root / "RETIRED.md").read_text())
            for name in ("llms.txt", "FOR-AGENTS.md"):
                self.assertIn("DISCLAIMER.md", (root / name).read_text())

    def test_front_page_groups_by_quadrant(self):
        """Findings table is grouped by quadrant, most important first; the weakest group is collapsed."""
        readme = (ROOT / "README.md").read_text()
        heads = ["### Well supported and worth doing now", "### Well supported, but of limited practical value",
                 "### Promising, but the evidence is still weak"]
        pos = [readme.index(h) for h in heads if h in readme]
        self.assertEqual(pos, sorted(pos))
        self.assertRegex(readme, r"<details><summary>Weak evidence and low practical value[^<]*</summary>")
        self.assertNotIn("### Weak evidence and low practical value", readme)
        self.assertNotIn("quadrantChart", readme)
        self.assertNotIn("| Evidence |", readme)

    def test_metadata_is_collapsed_not_frontmatter(self):
        """GitHub renders YAML frontmatter as a table; pages carry a collapsed block instead."""
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            pages = list((root / "findings").glob("F-*.md")) + list((root / "briefs").glob("*.md"))
            pages += list((root / "experiments").glob("X-*.md"))
            for p in pages + list((ROOT / "findings").glob("F-*.md")) + list((ROOT / "briefs").glob("*.md")):
                text = p.read_text()
                self.assertTrue(text.startswith(generate.FM_OPEN), p.name)
                self.assertFalse(text.startswith("---"), p.name)
                # a blank line must follow </details>, or GitHub swallows the heading into the HTML block
                self.assertIn("</details>\n\n", text, p.name)
            f1 = (root / "findings/F-0001-example-spec-first.md").read_text()
            end = f1.index(generate.FM_CLOSE) + len(generate.FM_CLOSE)
            self.assertTrue(f1[end:].startswith(generate.BANNER_BEGIN))

    def test_vendor_run_shown_plainly(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            f1 = (root / "findings/F-0001-example-spec-first.md").read_text()
            self.assertIn("**Includes vendor-run evidence** (S-0003 by ExampleVendor)", f1)
            self.assertIn("includes vendor-run", (root / "README.md").read_text())
            fj = json.loads((root / "feed/findings.json").read_text())["findings"][0]
            self.assertTrue(fj["vendor_run"])
            self.assertFalse(fj["vendor_only"])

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



class Promotion(unittest.TestCase):
    def test_atom_feed_from_changes(self):
        import xml.etree.ElementTree as ET
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            tree = ET.fromstring((root / "feed/atom.xml").read_text(encoding="utf-8"))
            ns = {"a": "http://www.w3.org/2005/Atom"}
            ch = json.loads((root / "feed/changes.json").read_text())["changes"]
            entries = tree.findall("a:entry", ns)
            self.assertEqual(len(entries), len(ch))
            self.assertEqual(tree.find("a:updated", ns).text, max(c["date"] for c in ch) + "T00:00:00Z")
            ids = [e.find("a:id", ns).text for e in entries]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertTrue(all(e.find("a:link", ns).get("href").startswith("https://") for e in entries))

    def test_same_day_changes_get_distinct_stable_atom_ids(self):
        """Two same-type changes to one entry on one day differ; published ids never move."""
        import xml.etree.ElementTree as ET
        ns = {"a": "http://www.w3.org/2005/Atom"}
        f1 = "findings/F-0001-example-spec-first.md"
        first = '  - "2027-01-11: added a vendor post S-0003 on the same technique"\n'

        def entries(root):
            regen(root)
            tree = ET.fromstring((root / "feed/atom.xml").read_text(encoding="utf-8"))
            return [(e.find("a:id", ns).text, getattr(e.find("a:summary", ns), "text", None))
                    for e in tree.findall("a:entry", ns)]

        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            before = entries(root)
            sub(root, f1, first, first + '  - "2027-01-11: second change"\n')
            after = entries(root)
            ids = [i for i, _ in after]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertTrue(set(before) <= set(after), "a published id changed")
            (new_id, note), = set(after) - set(before)
            self.assertEqual(note, "second change")
            self.assertTrue(new_id.endswith(":F-0001:amended:2027-01-11:2"), new_id)
            sub(root, f1, "second change\"\n", 'second change"\n  - "2027-01-12: later change"\n')
            self.assertTrue(set(after) <= set(entries(root)), "a later day moved an id")

    def test_open_test_wording_follows_experiment_status(self):
        for status, words, other in (("planned", "planned", "in progress"),
                                     ("running", "in progress", "planned")):
            with self.subTest(status), tempfile.TemporaryDirectory() as t:
                root = make_repo(t)
                sub(root, "experiments/X-0001-example-spec-first.md", "status: running", f"status: {status}")
                regen(root)
                page = (root / "findings/F-0001-example-spec-first.md").read_text()
                self.assertIn(f"**Test {words}**", page)
                self.assertNotIn(f"**Test {other}**", page)
                rows = [l for l in (root / "README.md").read_text().splitlines() if l.startswith("| [F-0001]")]
                self.assertIn(f"test {words}", rows[0])
                self.assertNotIn(f"test {other}", rows[0])
                fj = json.loads((root / "feed/findings.json").read_text())["findings"][0]
                self.assertEqual(fj["tests_in_progress"][0]["status"], status)

    def test_this_week_block_from_latest_brief(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            readme = (root / "README.md").read_text()
            self.assertIn("## This week", readme)
            self.assertIn("briefs/2027-W01.md", readme)
            block = readme.split("## This week")[1].split("## Current findings")[0]
            self.assertLessEqual(sum(1 for l in block.splitlines() if l.startswith("- ")), 5)
            self.assertIn("F-0001", block)

    def test_topic_pointers_render(self):
        with tempfile.TemporaryDirectory() as t:
            root = make_repo(t)
            (root / "sources").mkdir(exist_ok=True)
            (root / "sources/pointers.jsonl").write_text(json.dumps(
                {"topic": "planning", "title": "A study", "url": "https://example.org/x", "note": "n"}) + "\n")
            out = generate.generate(root)
            self.assertIn("[A study](https://example.org/x)", out["topics/planning.md"])


if __name__ == "__main__":
    unittest.main()
