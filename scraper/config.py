"""Settings for the scraper. Change these before the first run."""

# Site the relative links ("/community/...") belong to
# (ciid.dk redirects to www, so use www directly)
BASE_URL = "https://www.ciid.dk"

# Page(s) to start from. Fill in once we know the source.
START_URLS = [
  "https://www.ciid.dk/community",
]

# Generic client name: no personal details in requests
USER_AGENT = "ciid-alums-research-bot/0.1"

# Seconds to wait between requests (be gentle with the site)
DELAY = 1.5

# Fields every record has, in this order (also the CSV column order)
FIELDS = [
  "name",
  "year",
  "country",
  "image_url",
  "profile_url",
  "linkedin_url",
  "portfolio_site",
  "about",
  "keywords",
  "source",
]
