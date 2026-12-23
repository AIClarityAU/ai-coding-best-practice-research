import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import fetch_source  # noqa: E402


class FetchText(unittest.TestCase):
    def test_html_reduced_to_text_without_scripts(self):
        raw = b"<html><head><title>t</title><script>evil()</script></head><body><p>Abstract:  A  <b>b</b></p><p>c&amp;d</p></body></html>"
        out = fetch_source.to_text(raw, "text/html")
        self.assertNotIn("evil", out)
        self.assertIn("Abstract: A b", out)
        self.assertIn("c&d", out)

    def test_plain_text_kept(self):
        self.assertEqual(fetch_source.to_text(b"one\n\n  two  ", "text/plain"), "one\ntwo\n")


if __name__ == "__main__":
    unittest.main()
