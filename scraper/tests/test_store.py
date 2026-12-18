import unittest

from store import dedupe


class TestDedupe(unittest.TestCase):
  def test_removes_repeated_keys(self):
    rows = [{"id": 1}, {"id": 1}, {"id": 2}]
    unique, removed = dedupe(rows, "id")
    self.assertEqual(unique, [{"id": 1}, {"id": 2}])
    self.assertEqual(removed, 1)

  def test_keeps_rows_without_key(self):
    rows = [{"id": None}, {"id": None}]
    unique, removed = dedupe(rows, "id")
    self.assertEqual(len(unique), 2)
    self.assertEqual(removed, 0)


if __name__ == "__main__":
  unittest.main()
