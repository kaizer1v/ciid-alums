"""
Parse a saved HTML file (no network) into data/clean/alums.json.

Run from the project root:
  uv run --project scraper scraper/parse_file.py data/raw/structure.txt
"""
import sys
from pathlib import Path

from config import BASE_URL
from parse import parse_alums
from store import dedupe, write_json

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "clean" / "alums.json"
REQUIRED = ["name", "year", "country", "image_url", "profile_url"]


def main(path: str):
  src = Path(path)
  html = src.read_text(encoding="utf-8")
  records = parse_alums(html, BASE_URL, source=str(src))
  records, removed = dedupe(records, key="profile_url")
  write_json(records, OUT)

  print(f"{len(records)} records -> {OUT.relative_to(ROOT)} ({removed} duplicates removed)")
  # report gaps instead of filling them in
  for field in REQUIRED:
    missing = sum(1 for r in records if r[field] is None)
    if missing:
      print(f"  {missing} records missing {field}")


if __name__ == "__main__":
  main(sys.argv[1] if len(sys.argv) > 1 else "data/raw/structure.txt")
