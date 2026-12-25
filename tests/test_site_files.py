import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SiteFiles(unittest.TestCase):
    def test_no_literal_backslash_n(self):
        for rel in ("llms.txt", "docs/pages/llms.txt", "docs/pages/robots.txt"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotIn("\\n", text, rel)

    def test_robots_has_separate_directives(self):
        lines = (ROOT / "docs/pages/robots.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "User-agent: *")
        self.assertIn("Allow: /", lines)
        self.assertIn("Sitemap: https://nercari.github.io/Nercari/sitemap.xml", lines)

    def test_llms_has_separate_lines(self):
        for rel in ("llms.txt", "docs/pages/llms.txt"):
            lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
            self.assertEqual(lines[0], "# Nercari")
            self.assertIn("## Demos", lines)


if __name__ == "__main__":
    unittest.main()
