import unittest

from keywords import extract_keywords


class TestExtractKeywords(unittest.TestCase):
  def test_synonyms_map_to_one_keyword(self):
    self.assertEqual(extract_keywords("A UX/UI designer"), ["ui design", "ux design"])
    self.assertIn("ux design", extract_keywords("worked on user experience design"))

  def test_ordered_by_first_mention(self):
    self.assertEqual(extract_keywords("Prototyping, then service design"),
                     ["prototyping", "service design"])

  def test_school_name_is_not_a_skill(self):
    self.assertEqual(extract_keywords("joined the Interaction Design Programme"), [])
    self.assertEqual(extract_keywords("Copenhagen Institute of Interaction Design"), [])

  def test_known_false_positives_are_skipped(self):
    self.assertEqual(extract_keywords("Investment Climate Executive"), [])
    self.assertEqual(extract_keywords("an architect by education"), ["architecture"])
    self.assertEqual(extract_keywords("worked with video game companies"), ["game design"])
    self.assertEqual(extract_keywords("Glasgow School of Art"), [])

  def test_case_sensitive_acronyms(self):
    self.assertIn("ar / vr", extract_keywords("designing AR and VR solutions"))
    # "ar" inside normal words must not match
    self.assertNotIn("ar / vr", extract_keywords("a regular contributor"))

  def test_no_bio_is_none(self):
    self.assertIsNone(extract_keywords(None))


if __name__ == "__main__":
  unittest.main()
