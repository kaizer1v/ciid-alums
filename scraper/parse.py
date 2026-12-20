"""Pure logic: turn HTML into clean records. No network, easy to test."""
import re
import unicodedata
from urllib.parse import urljoin

from bs4 import BeautifulSoup


def clean_text(value):
  """Collapse whitespace; return None for empty strings."""
  if value is None:
    return None
  text = re.sub(r"\s+", " ", value).strip()
  return text or None


# typographic punctuation -> plain keyboard equivalents
PUNCTUATION = str.maketrans({
  "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
  "\u2013": "-", "\u2014": " - ", "\u2026": "...",
})


def plain_text(value):
  """
  Reduce text to plain readable characters.

  - curly quotes / dashes / ellipsis -> ' " - ...
  - every kind of whitespace (line breaks, tabs, non-breaking space) -> one space
  - invisible and symbol characters (zero-width joiners, emoji, control chars) -> removed
  - letters with accents are KEPT, so names stay correct ("Gómez", not "Gmez")

  Example:
    plain_text("He\u2019s a designer\u2014\nand maker \u200d\U0001F600")
    -> "He's a designer - and maker"
  """
  if value is None:
    return None
  # NFC joins letters with their accents into one character (e + ´ -> é)
  text = unicodedata.normalize("NFC", value).translate(PUNCTUATION)
  out = []
  for ch in text:
    cat = unicodedata.category(ch)
    if ch.isspace() or cat == "Zs":
      out.append(" ")
    elif cat in ("Cc", "Cf", "Co", "Cn", "Cs", "So"):
      # Cc control, Cf invisible format (zero-width), Co/Cn/Cs unassigned, So symbols/emoji
      continue
    else:
      out.append(ch)
  return clean_text("".join(out))


def to_year(value):
  """Pull a 4-digit year out of text, e.g. 'Class of 2014' -> 2014."""
  if not value:
    return None
  match = re.search(r"\b(19|20)\d{2}\b", value)
  return int(match.group()) if match else None


def parse_alums(html: str, base_url: str, source: str) -> list[dict]:
  """
  Find every alum card in the CIID community list and return one dict each.

  Each card (div.w-dyn-item) looks roughly like:
    <div role="listitem" class="visiting-faculty-pane w-dyn-item">
      <a href="/community/andres-gomez" class="link-block-44 w-inline-block">
        <img src="https://cdn.../photo.jpg">
      </a>
      <a href="/community/andres-gomez" class="link w-inline-block">
        <h6 fs-list-field="name">Andrés Gómez</h6>
      </a>
      <div class="alumnus-text">
        <div fs-list-field="year" class="text-block-18">2025</div>
        <div class="text-block-18 w-condition-invisible">&amp;</div>   <- hidden, skip
      </div>
      <div fs-list-field="country">Costa Rica</div>
    </div>

  Relative links ("/community/...") are made absolute with `base_url`.
  Missing pieces become None instead of crashing.
  """
  soup = BeautifulSoup(html, "lxml")
  records = []

  for card in soup.select("div.w-dyn-item[role=listitem]"):
    img = card.select_one("img[src]")
    name_el = card.select_one('[fs-list-field="name"]')
    country_el = card.select_one('[fs-list-field="country"]')
    link_el = card.select_one("a.link.w-inline-block[href]")
    # several .text-block-18 divs exist; Webflow hides the unused ones
    # with .w-condition-invisible, so take the first visible one
    year_el = card.select_one(".alumnus-text .text-block-18:not(.w-condition-invisible)")

    records.append({
      "name": clean_text(name_el.get_text()) if name_el else None,
      "year": to_year(year_el.get_text()) if year_el else None,
      # kept as written, e.g. "USA / France"; empty -> None
      "country": clean_text(country_el.get_text()) if country_el else None,
      "image_url": urljoin(base_url, img["src"]) if img else None,
      "profile_url": urljoin(base_url, link_el["href"]) if link_el else None,
      "source": source,
    })

  return records


def parse_profile(html: str) -> dict:
  """
  Pull the LinkedIn link, personal website and bio from one alum's detail page.

    <div class="div-block-254">
      <a href="https://www.linkedin.com/in/..." class="link-block-43 w-inline-block">  <- LinkedIn icon
      <a href="https://alecdavis.design/" class="link-block-42 w-inline-block">       <- link icon
    </div>
    <div class="rich-text-block-18 w-richtext"><p>...</p><p>...</p></div>

  Webflow keeps unused links in the page but hides them with
  .w-condition-invisible and href="#", so those are ignored.

  Returns {"linkedin_url", "portfolio_site", "about"}, each str | None.
  """
  soup = BeautifulSoup(html, "lxml")

  linkedin = None
  for a in soup.select("a.link-block-43.w-inline-block[href]"):
    # lower() because some are written "LinkedIn.com"
    if "linkedin.com" in a["href"].lower():
      linkedin = a["href"].strip()
      break

  portfolio = None
  site = soup.select_one("a.link-block-42.w-inline-block:not(.w-condition-invisible)[href]")
  if site and site["href"].strip() not in ("", "#"):
    portfolio = site["href"].strip()

  about = None
  # the two classes together; this skips the look-alike
  # "rich-text-block-18-copy" and the "Expertise" divs
  block = soup.select_one(".rich-text-block-18.w-richtext")
  if block:
    paragraphs = [plain_text(p.get_text(" ")) for p in block.find_all("p")]
    if not paragraphs:
      # bio written without <p> tags
      paragraphs = [plain_text(block.get_text(" "))]
    about = " ".join(p for p in paragraphs if p) or None

  return {"linkedin_url": linkedin, "portfolio_site": portfolio, "about": about}
