from __future__ import annotations

import argparse
import csv
import json
import sys
import ast
import re
from pathlib import Path


def load_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        expected = {"key", "source", "target"}
        if not reader.fieldnames or not expected.issubset(reader.fieldnames):
            raise ValueError(f"CSV must contain columns {sorted(expected)}: {path}")
        return [
            {
                "key": row.get("key", "") or "",
                "source": row.get("source", "") or "",
                "target": row.get("target", "") or "",
            }
            for row in reader
        ]


def load_json_rows(path: Path) -> list[dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError(f"JSON must contain a list of rows: {path}")

    rows: list[dict[str, str]] = []
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"JSON row {index} is not an object: {path}")
        try:
            key = str(item["key"])
            source = str(item["source"])
            target = str(item["target"])
        except KeyError as exc:
            raise ValueError(f"JSON row {index} is missing field {exc.args[0]!r}: {path}") from exc
        rows.append({"key": key, "source": source, "target": target})
    return rows


def write_csv_rows(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["key", "source", "target"])
        writer.writeheader()
        writer.writerows(rows)


def write_json_rows(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _split_po_blocks(text: str) -> list[str]:
    blocks = re.split(r"\n{2,}", text.strip("\n"))
    return [block for block in blocks if block.strip()]


def _po_unquote(line: str) -> str:
    return ast.literal_eval(line.strip())


def _po_collect_quoted(lines: list[str], start_index: int) -> tuple[str, int]:
    first = lines[start_index].split(" ", 1)[1].strip()
    parts = [_po_unquote(first)]
    index = start_index + 1
    while index < len(lines) and lines[index].startswith('"'):
        parts.append(_po_unquote(lines[index]))
        index += 1
    return "".join(parts), index


def _normalize_po_context(value: str) -> str:
    value = value.strip()
    if value.startswith(","):
        return value[1:]
    if "," in value:
        head, tail = value.split(",", 1)
        return f"{head}/{tail}"
    return value


def load_po_rows(path: Path) -> list[dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    rows: list[dict[str, str]] = []
    for block in _split_po_blocks(text):
        lines = block.splitlines()
        key = ""
        source = ""
        target = ""
        index = 0

        for line_index, line in enumerate(lines):
            if line.startswith("msgctxt "):
                key = _normalize_po_context(_po_collect_quoted(lines, line_index)[0])
                break

        while index < len(lines):
            line = lines[index]
            if line.startswith("msgid "):
                source, index = _po_collect_quoted(lines, index)
                continue
            if line.startswith("msgstr "):
                target, index = _po_collect_quoted(lines, index)
                continue
            index += 1

        if key:
            rows.append({"key": key, "source": source, "target": target})
    return rows


def _po_quote(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def fill_po_template(template_path: Path, translations: dict[str, str]) -> str:
    text = template_path.read_text(encoding="utf-8")
    blocks = _split_po_blocks(text)
    output_blocks: list[str] = []

    for block in blocks:
        lines = block.splitlines()
        key = ""
        for line_index, line in enumerate(lines):
            if line.startswith("msgctxt "):
                key = _normalize_po_context(_po_collect_quoted(lines, line_index)[0])
                break

        if key and key in translations:
            new_lines: list[str] = []
            index = 0
            while index < len(lines):
                line = lines[index]
                if line.startswith("msgstr "):
                    new_lines.append(f'msgstr {_po_quote(translations[key])}')
                    index += 1
                    while index < len(lines) and lines[index].startswith('"'):
                        index += 1
                    continue
                new_lines.append(line)
                index += 1
            output_blocks.append("\n".join(new_lines))
        else:
            output_blocks.append(block)

    return "\n\n".join(output_blocks) + "\n"


def command_json_to_csv(args: argparse.Namespace) -> int:
    write_csv_rows(Path(args.output), load_json_rows(Path(args.input)))
    return 0


def command_csv_to_json(args: argparse.Namespace) -> int:
    write_json_rows(Path(args.output), load_csv_rows(Path(args.input)))
    return 0


def command_po_to_csv(args: argparse.Namespace) -> int:
    write_csv_rows(Path(args.output), load_po_rows(Path(args.input)))
    return 0


def command_json_to_po(args: argparse.Namespace) -> int:
    translations = {row["key"]: row["target"] for row in load_json_rows(Path(args.input))}
    output = fill_po_template(Path(args.template), translations)
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(output, encoding="utf-8")
    return 0


def command_stats(args: argparse.Namespace) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    path = Path(args.input)
    rows = load_json_rows(path) if path.suffix.lower() == ".json" else load_csv_rows(path)

    filled = 0
    empty = 0
    same = 0
    for row in rows:
        source = row["source"].strip()
        target = row["target"].strip()
        if not target:
            empty += 1
        else:
            filled += 1
            if target == source:
                same += 1

    print(f"Filled: {filled}")
    print(f"Empty: {empty}")
    print(f"Same as source: {same}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Utilities for JSON/CSV Unreal localization working files."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    json_to_csv = subparsers.add_parser("json-to-csv", help="Convert working JSON to UnrealLocres CSV")
    json_to_csv.add_argument("--input", required=True)
    json_to_csv.add_argument("--output", required=True)
    json_to_csv.set_defaults(func=command_json_to_csv)

    csv_to_json = subparsers.add_parser("csv-to-json", help="Convert working CSV to JSON")
    csv_to_json.add_argument("--input", required=True)
    csv_to_json.add_argument("--output", required=True)
    csv_to_json.set_defaults(func=command_csv_to_json)

    po_to_csv = subparsers.add_parser("po-to-csv", help="Convert a PO file to UnrealLocres CSV")
    po_to_csv.add_argument("--input", required=True)
    po_to_csv.add_argument("--output", required=True)
    po_to_csv.set_defaults(func=command_po_to_csv)

    json_to_po = subparsers.add_parser("json-to-po", help="Inject JSON translations into a PO template")
    json_to_po.add_argument("--input", required=True)
    json_to_po.add_argument("--template", required=True)
    json_to_po.add_argument("--output", required=True)
    json_to_po.set_defaults(func=command_json_to_po)

    stats = subparsers.add_parser("stats", help="Show translation fill stats for CSV or JSON")
    stats.add_argument("--input", required=True)
    stats.set_defaults(func=command_stats)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
