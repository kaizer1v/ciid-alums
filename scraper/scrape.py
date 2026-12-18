"""
Entry point: fetch -> parse -> dedupe -> save.

Run from the project root:
  uv run --project scraper scraper/scrape.py
"""
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from config import BASE_URL, START_URLS, FIELDS
from fetch import allowed_by_robots, fetch
from parse import parse_alums
from store import dedupe, write_csv, write_json

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"


def main():
  records = []
  failed = []

  for url in START_URLS:
    if not allowed_by_robots(url):
      print(f"skip (robots.txt): {url}")
      continue
    try:
      # one raw folder per source site
      html = fetch(url, RAW / urlparse(url).netloc)
    except Exception as err:
      failed.append((url, str(err)))
      continue
    records += parse_alums(html, BASE_URL, source=url)

  records, removed = dedupe(records, key="profile_url")

  stamp = date.today().isoformat()
  write_json(records, CLEAN / "alums.json")  # stable name the web page reads
  write_csv(records, CLEAN / f"alums_{stamp}.csv", FIELDS)

  print(f"{len(records)} records, {removed} duplicates removed")
  for url, err in failed:
    print(f"failed: {url} -> {err}")


if __name__ == "__main__":
  main()
