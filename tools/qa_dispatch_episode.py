from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


SUSPICIOUS_PATTERNS = [
    ("formal_address", re.compile(r"\b(Вие|Вас|Ви|Ваш|Вашият|Вашата|Вашето|Вашите)\b")),
    ("possible_masc_participle", re.compile(r"\b(бил|направил|казал|видял|дошъл|отишъл|готов|сигурен|изпратен)\b", re.IGNORECASE)),
    ("possible_fem_participle", re.compile(r"\b(била|направила|казала|видяла|дошла|отишла|готова|сигурна|изпратена)\b", re.IGNORECASE)),
    ("russian_leftover", re.compile(r"[ыэё]|(?:\bчто\b|\bэто\b|\bтебя\b|\bсейчас\b)", re.IGNORECASE)),
    # Keep this separate from the broad English heuristic: handles can be
    # intentional personal usernames, or visible organization/brand names
    # that still need localization.
    ("latin_handle", re.compile(r"@[A-Za-z][A-Za-z0-9_-]{2,}")),
    ("english_leftover", re.compile(r"[A-Za-z]{4,}")),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Lightweight QA report for Dispatch Bulgarian working JSON.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    rows = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report: list[str] = ["# Dispatch QA Report", "", f"Input: `{args.input}`", ""]
    counts = {name: 0 for name, _ in SUSPICIOUS_PATTERNS}
    findings: list[str] = []

    for index, row in enumerate(rows, start=1):
        key = row.get("key", "")
        target = row.get("target", "")
        if not target.strip():
            continue
        row_flags = []
        for name, pattern in SUSPICIOUS_PATTERNS:
            if pattern.search(target):
                counts[name] += 1
                row_flags.append(name)
        if row_flags:
            findings.append(f"- `{index}` `{key}` [{', '.join(row_flags)}]: {target}")

    report.append("## Summary")
    report.append("")
    for name, count in counts.items():
        report.append(f"- {name}: {count}")
    report.append("")
    report.append("## Findings")
    report.append("")
    report.extend(findings or ["No heuristic findings."])
    report.append("")

    Path(args.output).write_text("\n".join(report), encoding="utf-8")
    print(f"Wrote QA report: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
