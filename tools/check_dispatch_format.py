from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def visible(value: str) -> str:
    return value.replace("\\t", "␉").replace(" ", "␠").replace("|", "│")


def edge(value: str) -> tuple[str, str]:
    leading = re.match(r"^[ \t]*", value).group(0)
    trailing = re.search(r"[ \t]*$", value).group(0)
    return leading, trailing


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Dispatch localization whitespace and | separators.")
    parser.add_argument("--input", nargs="+", required=True, help="Working JSON files to inspect")
    parser.add_argument("--output", help="Optional Markdown report path")
    args = parser.parse_args()

    report: list[str] = ["# Dispatch format QA", ""]
    total = {"records": 0, "bar_mismatch": 0, "edge_mismatch": 0}

    for filename in args.input:
        path = Path(filename)
        rows = json.loads(path.read_text(encoding="utf-8"))
        report.append(f"## {path.name}")
        report.append("")
        report.append(f"Records: {len(rows)}")
        report.append("")
        findings: list[str] = []

        for index, row in enumerate(rows, start=1):
            source = row.get("source", "")
            target = row.get("target", "")
            source_bars = source.count("|")
            target_bars = target.count("|")
            source_edge = edge(source)
            target_edge = edge(target)
            segment_edges_differ = False

            if source_bars == target_bars:
                source_segments = source.split("|")
                target_segments = target.split("|")
                segment_edges_differ = any(
                    edge(src_segment) != edge(tgt_segment)
                    for src_segment, tgt_segment in zip(source_segments, target_segments)
                )

            if source_bars != target_bars:
                total["bar_mismatch"] += 1
                findings.append(
                    f"- `{index}` `{row.get('key', '')}` [bars {source_bars}->{target_bars}]\n"
                    f"  - source: `{visible(source)}`\n"
                    f"  - target: `{visible(target)}`"
                )

            if source_edge != target_edge or segment_edges_differ:
                total["edge_mismatch"] += 1
                findings.append(
                    f"- `{index}` `{row.get('key', '')}` [edge whitespace differs]\n"
                    f"  - source: `{visible(source)}`\n"
                    f"  - target: `{visible(target)}`"
                )

        total["records"] += len(rows)
        report.extend(findings or ["No format findings."])
        report.append("")

    report.insert(2, f"Totals: {total['records']} records; {total['bar_mismatch']} `|` count mismatches; {total['edge_mismatch']} whitespace findings.")
    output = "\n".join(report) + "\n"
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Wrote format report: {args.output}")
    else:
        print(output, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
