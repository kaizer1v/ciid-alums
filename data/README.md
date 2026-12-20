# Data

| Folder | What's in it |
|---|---|
| `raw/` | Untouched HTML from each source, one folder per site. Not committed. |
| `clean/` | Structured output: `alums.json` (read by the web page) and dated CSVs. |

## Sources
- CIID community list (saved as `raw/structure.txt`) and each alum's page on https://www.ciid.dk/community/..., collected 2026-12-17. `robots.txt` allows crawling.

## Fields
| Field | Type | Notes |
|---|---|---|
| `name` | string | |
| `year` | int \| null | Graduation year |
| `country` | string \| null | As written on the site, e.g. `USA / France` |
| `image_url` | string \| null | Profile photo (absolute URL) |
| `profile_url` | string \| null | Detail page on www.ciid.dk; used to remove duplicates |
| `linkedin_url` | string \| null | From the profile page (`a.link-block-43`) |
| `portfolio_site` | string \| null | Personal site/portfolio linked next to LinkedIn (`a.link-block-42`) |
| `about` | string \| null | Bio paragraphs merged into plain text |
| `keywords` | string[] \| null | Design-related terms found in `about` (disciplines, roles, domains, tools, interests), in order of first mention. Vocabulary lives in `scraper/keywords.py`. `null` when there is no bio. |
| `source` | string | File or page the record came from |

## Known gaps
- 16 of 323 have no `country` on the site.
- 15 of 323 have no `linkedin_url`. One (Ritika Mathur) links to a LinkedIn *search* URL, not a profile, and is kept as published.
- 234 of 323 have no `about`: their pages contain no bio text.
- Only 11 of 323 list a `portfolio_site`. Some are Behance pages or a short link (`figma.fun`), kept as published.
