from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


PATTERNS = {
    "masc_participle": re.compile(r"\b(бил|направил|казал|видял|дошъл|отишъл|готов|сигурен|изпратен|роден|убеден|разтревожен)\b", re.IGNORECASE),
    "fem_participle": re.compile(r"\b(била|направила|казала|видяла|дошла|отишла|готова|сигурна|изпратена|родена|убедена|разтревожена)\b", re.IGNORECASE),
    "formal_address": re.compile(r"\b(Вие|Вас|Ви|Ваш|Вашият|Вашата|Вашето|Вашите)\b"),
    "you_plural": re.compile(r"\b(направихте|казахте|видяхте|отидохте|дойдохте|искахте|можете|трябваше да|сте)\b", re.IGNORECASE),
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a context review file for likely Bulgarian gender/register issues.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--references", default="")
    parser.add_argument("--context", type=int, default=2)
    args = parser.parse_args()

    rows = json.loads(Path(args.input).read_text(encoding="utf-8"))
    references = {}
    if args.references:
        for item in json.loads(Path(args.references).read_text(encoding="utf-8")):
            references[item["key"]] = item
    flagged: list[tuple[int, list[str]]] = []
    for index, row in enumerate(rows):
        target = row.get("target", "")
        flags = [name for name, pattern in PATTERNS.items() if pattern.search(target)]
        if flags:
            flagged.append((index, flags))

    lines = ["# Episode 102 Gender/Register Context", "", f"Input: `{args.input}`", "", f"Flagged rows: {len(flagged)}", ""]
    for index, flags in flagged:
        row = rows[index]
        lines.append(f"## Row {index + 1}: `{row.get('key', '')}`")
        lines.append("")
        lines.append(f"Flags: {', '.join(flags)}")
        lines.append("")
        start = max(0, index - args.context)
        end = min(len(rows), index + args.context + 1)
        for ctx_index in range(start, end):
            ctx = rows[ctx_index]
            marker = ">>" if ctx_index == index else "  "
            lines.append(f"{marker} {ctx_index + 1}. `{ctx.get('key', '')}`")
            lines.append(f"   EN: {ctx.get('source', '')}")
            lines.append(f"   BG: {ctx.get('target', '')}")
            ref = references.get(ctx.get("key", ""))
            if ref:
                if ref.get("source_location"):
                    lines.append(f"   LOC: {ref['source_location']}")
                for culture in ("ru", "es", "fr", "it", "pt-BR", "de"):
                    if ref.get(culture):
                        lines.append(f"   {culture}: {ref[culture]}")
            lines.append("")

    Path(args.output).write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(flagged)} flagged rows to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
