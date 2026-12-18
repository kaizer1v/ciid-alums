"""Network side: download pages politely and keep a raw copy on disk."""
import hashlib
import time
from pathlib import Path
from urllib import robotparser
from urllib.parse import urljoin

import requests

from config import USER_AGENT, DELAY


def allowed_by_robots(url: str) -> bool:
  """Check the site's robots.txt before fetching anything."""
  rp = robotparser.RobotFileParser()
  rp.set_url(urljoin(url, "/robots.txt"))
  try:
    rp.read()
  except OSError:
    # no robots.txt reachable: treat as allowed, but stay gentle
    return True
  return rp.can_fetch(USER_AGENT, url)


def fetch(url: str, raw_dir: Path, use_cache: bool = True) -> str:
  """
  Return the HTML for `url`, saving it to `raw_dir` so parsing can be
  re-run without hitting the site again.

  Example:
    html = fetch("https://example.com/alumni", Path("data/raw/example"))
    # -> saved as data/raw/example/<hash-of-url>.html
  """
  raw_dir.mkdir(parents=True, exist_ok=True)
  # the url hash gives each page a stable, filesystem-safe filename
  name = hashlib.sha1(url.encode()).hexdigest()[:12] + ".html"
  path = raw_dir / name

  if use_cache and path.exists():
    return path.read_text(encoding="utf-8")

  res = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=20)
  if res.status_code in (403, 429):
    # stop rather than work around blocks or rate limits
    raise RuntimeError(f"Blocked or rate-limited ({res.status_code}) at {url}")
  res.raise_for_status()

  path.write_text(res.text, encoding="utf-8")
  time.sleep(DELAY)
  return res.text
