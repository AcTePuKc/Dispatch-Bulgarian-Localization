from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path


SOURCE_LOCATION_RE = re.compile(r"^#\. SourceLocation:\s*(.*)$")
KEY_RE = re.compile(r"^#\. Key:\s*(.*)$")


def read_working_json(path: Path) -> list[dict[str, str]]:
    return json.loads(path.read_text(encoding="utf-8"))


def read_locres_csv(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return {row["key"]: row.get("source", "") or "" for row in reader}


def read_po_locations(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    locations: dict[str, str] = {}
    pending_key = ""
    pending_location = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        key_match = KEY_RE.match(line)
        if key_match:
            pending_key = "/" + key_match.group(1).strip()
            continue
        location_match = SOURCE_LOCATION_RE.match(line)
        if location_match:
            pending_location = location_match.group(1).strip()
            continue
        if line.startswith("msgctxt ") and pending_key:
            locations[pending_key] = pending_location
            pending_key = ""
            pending_location = ""
    return locations


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a combined reference table for Dispatch localization QA.")
    parser.add_argument("--working", required=True)
    parser.add_argument("--csv-dir", required=True)
    parser.add_argument("--po", required=True)
    parser.add_argument("--output-csv", required=True)
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--cultures", nargs="+", default=["ru", "es", "fr", "it", "pt-BR", "de"])
    args = parser.parse_args()

    rows = read_working_json(Path(args.working))
    csv_dir = Path(args.csv_dir)
    refs = {culture: read_locres_csv(csv_dir / f"{culture}.csv") for culture in args.cultures}
    official_en = read_locres_csv(csv_dir / "en.csv")
    locations = read_po_locations(Path(args.po))

    output_rows: list[dict[str, str]] = []
    for index, row in enumerate(rows, start=1):
        key = row["key"]
        output = {
            "row": str(index),
            "key": key,
            "source_location": locations.get(key, ""),
            "source": official_en.get(key, row.get("source", "")),
            "bg": row.get("target", ""),
        }
        for culture in args.cultures:
            output[culture] = refs[culture].get(key, "")
        output_rows.append(output)

    fieldnames = ["row", "key", "source_location", "source", "bg", *args.cultures]
    csv_path = Path(args.output_csv)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output_rows)

    json_path = Path(args.output_json)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(output_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(output_rows)} rows to {csv_path} and {json_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
