"""
Add a `keywords` list to every record in data/clean/alums.json,
extracted from its `about` text (no network).

Run from the project root:
  uv run --project scraper scraper/add_keywords.py
"""
import json
from collections import Counter
from pathlib import Path

from keywords import extract_keywords
from store import write_json

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "clean" / "alums.json"


def main():
  alums = json.loads(DATA.read_text(encoding="utf-8"))
  for alum in alums:
    alum["keywords"] = extract_keywords(alum.get("about"))
  write_json(alums, DATA)

  with_about = [a for a in alums if a["about"]]
  empty = [a["name"] for a in with_about if not a["keywords"]]
  counts = Counter(k for a in with_about for k in a["keywords"])
  print(f"keywords added for {len(with_about)} bios ({len(alums) - len(with_about)} have no bio -> null)")
  print(f"  bios with no keyword match: {len(empty)} {empty}")
  print("  most common:", ", ".join(f"{k} ({n})" for k, n in counts.most_common(15)))


if __name__ == "__main__":
  main()
