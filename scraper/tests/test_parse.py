import importlib.util
import unittest
from pathlib import Path

HAS_BS4 = importlib.util.find_spec("bs4") is not None
FIXTURE = Path(__file__).parent / "fixtures" / "alums.html"


@unittest.skipUnless(HAS_BS4, "beautifulsoup4 not installed (run: uv sync --project scraper)")
class TestParseAlums(unittest.TestCase):
  def setUp(self):
    from parse import parse_alums
    html = FIXTURE.read_text(encoding="utf-8")
    self.rows = parse_alums(html, "https://ciid.dk", source="fixture")

  def test_finds_every_card(self):
    self.assertEqual(len(self.rows), 2)

  def test_extracts_and_cleans_fields(self):
    self.assertEqual(self.rows[0], {
      "name": "Andrés Gómez",
      "year": 2025,
      "country": "USA / France",
      "image_url": "https://cdn.example.com/ada.jpg",
      "profile_url": "https://ciid.dk/community/andres-gomez",
      "source": "fixture",
    })

  def test_missing_fields_are_none(self):
    row = self.rows[1]
    self.assertEqual(row["name"], "No Photo")
    self.assertIsNone(row["image_url"])
    self.assertIsNone(row["year"])
    self.assertIsNone(row["country"])


@unittest.skipUnless(HAS_BS4, "beautifulsoup4 not installed")
class TestHelpers(unittest.TestCase):
  def test_to_year(self):
    from parse import to_year
    self.assertEqual(to_year("Class of 1999"), 1999)
    self.assertIsNone(to_year("n/a"))


@unittest.skipUnless(HAS_BS4, "beautifulsoup4 not installed")
class TestParseProfile(unittest.TestCase):
  def test_real_profile_page(self):
    from parse import parse_profile
    html = (Path(__file__).parent / "fixtures" / "profile.html").read_text(encoding="utf-8")
    row = parse_profile(html)
    self.assertEqual(row["linkedin_url"], "https://www.linkedin.com/in/andres-gomez-89443017a/")
    self.assertIsNone(row["portfolio_site"])  # hidden link-block-42 with href="#"
    self.assertTrue(row["about"].startswith("Andrés Gómez is an Industrial Design Engineer"))
    # merged paragraphs: no line breaks, no zero-width chars, no curly dashes
    for bad in ["\n", "\u200d", "\u2014", "  "]:
      self.assertNotIn(bad, row["about"])

  def test_missing_pieces_are_none(self):
    from parse import parse_profile
    html = ("<html><a class='link-block-43 w-inline-block' href='#'></a>"
            "<a class='link-block-42 w-inline-block w-condition-invisible' href='#'></a></html>")
    self.assertEqual(parse_profile(html),
                     {"linkedin_url": None, "portfolio_site": None, "about": None})

  def test_portfolio_and_mixed_case_linkedin(self):
    from parse import parse_profile
    html = ("<div><a class='link-block-43 w-inline-block' href='http://LinkedIn.com/in/jill'></a>"
            "<a class='link-block-42 w-inline-block' href='https://alecdavis.design/'></a></div>")
    row = parse_profile(html)
    self.assertEqual(row["linkedin_url"], "http://LinkedIn.com/in/jill")
    self.assertEqual(row["portfolio_site"], "https://alecdavis.design/")

  def test_plain_text(self):
    from parse import plain_text
    self.assertEqual(plain_text("He\u2019s a designer\u2014\nand  maker \u200d\U0001F600"),
                     "He's a designer - and maker")


if __name__ == "__main__":
  unittest.main()
