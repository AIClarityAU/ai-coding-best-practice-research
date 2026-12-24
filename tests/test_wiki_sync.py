"""Wiki tab sync tests: naming, link rewriting, metadata collapse, exclusion, collisions."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import wiki_sync as ws  # noqa: E402


def tree(t, files):
    root = Path(t)
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return root


BASE = {
    "README.md": "# Hi\n[f](findings/F-1-a.md#x) [m](METHODOLOGY.md) [feed](feed/l.json) [b](briefs/w.md)\n",
    "METHODOLOGY.md": "# Methodology\n",
    "findings/F-1-a.md": "<details><summary>Metadata</summary>\n\n```yaml\nid: F-1\n```\n\n</details>\n\n# A\n[t](../topics/t.md)\n",
    "topics/t.md": "# Topic\n",
    "feed/l.json": "{}",
    "briefs/w.md": "# brief\n",
}


class WikiSync(unittest.TestCase):
    def build(self, files):
        with tempfile.TemporaryDirectory() as t:
            return ws.build(tree(t, files))

    def test_page_names(self):
        self.assertEqual(ws.page_name("README.md"), "Home")
        self.assertEqual(ws.page_name("METHODOLOGY.md"), "METHODOLOGY")
        self.assertEqual(ws.page_name("findings/F-1-a.md"), "findings-F-1-a")

    def test_links_rewritten(self):
        pages, errors = self.build(BASE)
        self.assertEqual(errors, [])
        home = pages["Home.md"]
        self.assertIn("(findings-F-1-a#x)", home)
        self.assertIn("(METHODOLOGY)", home)
        self.assertIn(ws.BLOB + "feed/l.json", home)
        self.assertIn(ws.BLOB + "briefs/w.md", home)
        self.assertIn("(topics-t)", pages["findings-F-1-a.md"])

    def test_links_in_code_fence_untouched(self):
        files = dict(BASE, **{"METHODOLOGY.md": "```\n[x](nope.md)\n```\n"})
        _, errors = self.build(files)
        self.assertEqual(errors, [])

    def test_broken_link_reported(self):
        _, errors = self.build(dict(BASE, **{"topics/t.md": "[x](missing.md)\n"}))
        self.assertTrue(any("broken link" in e for e in errors))

    def test_metadata_collapsed(self):
        pages, _ = self.build(BASE)
        self.assertTrue(pages["findings-F-1-a.md"].startswith("<details><summary>Metadata</summary>"))
        raw = ws.collapse_frontmatter("---\nname: x\n---\n# T\n")
        self.assertTrue(raw.startswith("<details><summary>Metadata</summary>"))
        self.assertIn("name: x", raw)
        self.assertIn("# T", raw)
        self.assertNotIn("\n---\n", raw)

    def test_exclusion_rule(self):
        for rel in ("scripts/a.md", "tests/a.md", "briefs/a.md", "log/a.md", ".github/a.md",
                    ".private-cache/a.md", "docs/a.md", "findings/.hidden/a.md", "LICENSE", "feed/a.json"):
            self.assertFalse(ws.is_published(rel), rel)
        for rel in ("README.md", "topics/a.md", "findings/F-1.md", "experiments/X-1.md"):
            self.assertTrue(ws.is_published(rel), rel)
        pages, _ = self.build(BASE)
        self.assertNotIn("briefs-w.md", pages)

    def test_collision_detected(self):
        files = dict(BASE, **{"topics-t.md": "# clash\n"})
        _, errors = self.build(files)
        self.assertTrue(any("collision" in e for e in errors))

    def test_generated_pages(self):
        pages, _ = self.build(BASE)
        self.assertIn("[Topic](topics-t)", pages["_Sidebar.md"])
        self.assertIn("overwritten", pages["_Footer.md"])
        self.assertIn(ws.REPO, pages["_Footer.md"])

    def test_real_tree_clean(self):
        _, errors = ws.build(Path(__file__).resolve().parent.parent)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
