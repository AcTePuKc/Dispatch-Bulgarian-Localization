from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


EDGE_RE = re.compile(r"^[ \t]*|[ \t]*$")


def edges(value: str) -> tuple[str, str]:
    if value.strip(" \t") == "":
        return "", value
    leading = re.match(r"^[ \t]*", value).group(0)
    trailing = re.search(r"[ \t]*$", value).group(0)
    return leading, trailing


def align_edges(source: str, target: str) -> str:
    source_segments = source.split("|")
    target_segments = target.split("|")
    if len(source_segments) != len(target_segments):
        return target

    aligned: list[str] = []
    for source_segment, target_segment in zip(source_segments, target_segments):
        source_leading, source_trailing = edges(source_segment)
        target_leading, target_trailing = edges(target_segment)
        start = len(target_leading)
        end = len(target_segment) - len(target_trailing) if target_trailing else len(target_segment)
        core = target_segment[start:end]
        aligned.append(source_leading + core + source_trailing)
    return "|".join(aligned)


def main() -> int:
    parser = argparse.ArgumentParser(description="Copy source edge whitespace to matching Bulgarian segments.")
    parser.add_argument("--input", nargs="+", required=True)
    args = parser.parse_args()

    changed = 0
    for filename in args.input:
        path = Path(filename)
        rows = json.loads(path.read_text(encoding="utf-8"))
        for row in rows:
            target = row.get("target", "")
            aligned = align_edges(row.get("source", ""), target)
            if aligned != target:
                row["target"] = aligned
                changed += 1
        path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Updated {path}: {sum(1 for row in rows if align_edges(row.get('source', ''), row.get('target', '')) == row.get('target', ''))} rows checked")

    print(f"Changed rows: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
