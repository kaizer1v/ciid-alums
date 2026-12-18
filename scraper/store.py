"""Write records to CSV / JSON and remove duplicates."""
import csv
import json
from pathlib import Path


def dedupe(records: list[dict], key: str) -> tuple[list[dict], int]:
  """
  Keep the first record for each value of `key`.
  Records with no key are kept (we can't tell if they repeat).

  Returns (unique_records, number_removed).
  """
  seen = set()
  unique = []
  for r in records:
    k = r.get(key)
    if k is not None and k in seen:
      continue
    if k is not None:
      seen.add(k)
    unique.append(r)
  return unique, len(records) - len(unique)


def write_json(records: list[dict], path: Path) -> None:
  path.parent.mkdir(parents=True, exist_ok=True)
  path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")


def write_csv(records: list[dict], path: Path, fields: list[str]) -> None:
  path.parent.mkdir(parents=True, exist_ok=True)
  with path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)
