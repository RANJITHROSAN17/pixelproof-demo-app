"""Structure tests for the demo app.

These PASS on both main and the broken branch — deliberately.
They prove the demo's punchline: tests are green while the UI is broken,
and only Proof's screenshot evidence catches it.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestStructure(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.css = (ROOT / "styles.css").read_text(encoding="utf-8")

    def test_has_header_logo_and_nav(self):
        self.assertIn('class="logo"', self.html)
        self.assertIn('class="nav"', self.html)
        self.assertIn("Sign in", self.html)

    def test_has_hero_and_cards(self):
        self.assertIn("<h1>", self.html)
        self.assertEqual(self.html.count('class="card"'), 3)

    def test_responsive_rules_exist(self):
        self.assertRegex(self.css, r"@media\s*\(max-width:\s*640px\)")

    def test_nav_links_have_targets(self):
        links = re.findall(r'<nav class="nav".*?</nav>', self.html, re.S)[0]
        hrefs = re.findall(r'href="([^"]+)"', links)
        self.assertGreaterEqual(len(hrefs), 4)


if __name__ == "__main__":
    unittest.main()
