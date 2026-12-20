"""
Open each alum's profile_url and add `linkedin_url` + `about` to alums.json.

Run from the project root:
  uv run --project scraper scraper/enrich.py

Pages are cached in data/raw/www.ciid.dk/, so a re-run only downloads
pages it doesn't have yet (and re-parses everything from the cache).
"""
import json
from pathlib import Path
from urllib.parse import urlparse

from config import BASE_URL, FIELDS
from fetch import allowed_by_robots, fetch
from parse import parse_profile
from store import write_json

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "clean" / "alums.json"
RAW = ROOT / "data" / "raw"


def main():
  alums = json.loads(DATA.read_text(encoding="utf-8"))
  if not allowed_by_robots(BASE_URL + "/community/"):
    raise SystemExit("robots.txt disallows profile pages: stopping")

  failed = []
  for i, alum in enumerate(alums, 1):
    url = alum.get("profile_url")
    # set the keys up front so every record has the same shape
    alum["linkedin_url"] = None
    alum["portfolio_site"] = None
    alum["about"] = None
    if not url:
      continue
    try:
      html = fetch(url, RAW / urlparse(url).netloc)
    except RuntimeError as err:
      # 403/429: the site is pushing back, so stop instead of hammering it
      print(f"stopping: {err}")
      failed.append(url)
      break
    except Exception as err:
      failed.append(url)
      print(f"  failed {url}: {err}")
      continue
    alum.update(parse_profile(html))
    if i % 25 == 0:
      print(f"{i}/{len(alums)}", flush=True)

  # same key order in every record (FIELDS first, anything else after)
  alums = [{**{k: a.get(k) for k in FIELDS}, **a} for a in alums]
  write_json(alums, DATA)
  print(f"done: {len(alums)} records")
  print(f"  with linkedin: {sum(1 for a in alums if a['linkedin_url'])}")
  print(f"  with portfolio:{sum(1 for a in alums if a['portfolio_site'])}")
  print(f"  with about:    {sum(1 for a in alums if a['about'])}")
  print(f"  failed pages:  {len(failed)}")
  for url in failed:
    print(f"    {url}")


if __name__ == "__main__":
  main()
