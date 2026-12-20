from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def extract_ascii_strings(path: Path, min_len: int) -> list[str]:
    data = path.read_bytes()
    pattern = rb"[\x20-\x7e]{" + str(min_len).encode("ascii") + rb",}"
    return sorted(set(match.decode("ascii", "ignore") for match in re.findall(pattern, data)))


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract readable FMOD bank strings for reference.")
    parser.add_argument("--bank", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--contains", default="")
    parser.add_argument("--min-len", type=int, default=5)
    args = parser.parse_args()

    strings = extract_ascii_strings(Path(args.bank), args.min_len)
    if args.contains:
        needle = args.contains.lower()
        strings = [value for value in strings if needle in value.lower()]

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(strings, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(strings)} strings to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
