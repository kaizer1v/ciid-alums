# ciid-alums

Collect information about CIID alumni and show it on a simple web page.

```
ciid-alums/
├── scraper/        Python: fetch → parse → save   (information-gathering)
│   ├── config.py     start URLs, delay, fields
│   ├── fetch.py      polite downloads + raw cache + robots.txt check
│   ├── parse.py      HTML → records (pure, tested)
│   ├── store.py      dedupe + CSV/JSON writers
│   └── scrape.py     entry point
├── data/
│   ├── raw/          cached HTML (not committed)
│   ├── clean/        alums.json + dated CSVs
│   └── README.md     sources, fields, gaps
└── web/            plain HTML/CSS/JS viewer      (web-developer)
    ├── index.html
    ├── css/main.css
    └── js/  main.js · components/ · utils/
```

## Scraper
```bash
uv sync --project scraper                     # install requests, bs4, lxml into scraper/.venv
uv run --project scraper scraper/scrape.py    # writes data/clean/alums.json + .csv
```
Before the first run, set `START_URLS` in `scraper/config.py` and update the
selectors in `scraper/parse.py` to match the real page.

## Web page
```bash
cd web && npm start    # serves the project root at http://localhost:8000/web/
```
Served from the root so the page can read `../data/clean/alums.json`.

## Tests
```bash
uv run --project scraper python -m unittest discover -s scraper/tests -t scraper
cd web && npm test
```

## Ground rules
- Respect `robots.txt` and site terms; one request at a time with a delay.
- Collect only public, professional info (name, programme, year, profile link):
  no personal contact details.
- Never fill in missing values: leave them empty and note gaps in `data/README.md`.
