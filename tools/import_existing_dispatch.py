from __future__ import annotations

import argparse
import csv
import json
import shutil
import subprocess
from pathlib import Path


def parse_psd1_value(text: str, name: str) -> str:
    marker = f"{name} = "
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith(marker):
            return stripped.split("=", 1)[1].strip().strip('"')
    return ""


def parse_psd1_targets(text: str) -> list[str]:
    targets: list[str] = []
    in_targets = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("Targets = @("):
            in_targets = True
            continue
        if in_targets and stripped.startswith(")"):
            break
        if in_targets and stripped.startswith('"'):
            targets.append(stripped.rstrip(",").strip('"'))
    return targets


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return [
            {
                "key": row.get("key", "") or "",
                "source": row.get("source", "") or "",
                "target": row.get("target", "") or "",
            }
            for row in reader
        ]


def write_csv_rows(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["key", "source", "target"])
        writer.writeheader()
        writer.writerows(rows)


def write_json_rows(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def has_cyrillic(value: str) -> bool:
    return any("А" <= char <= "я" or char in "ЁёІіЇїЄє" for char in value)


def load_legacy_translation(path: Path) -> tuple[dict[str, str], dict[str, str]]:
    if not path.exists():
        return {}, {}

    targets: dict[str, str] = {}
    sources: dict[str, str] = {}
    for row in read_csv_rows(path):
        key = row["key"]
        source = row["source"]
        target = row["target"]
        if source:
            sources[key] = source
        if target.strip():
            targets[key] = target
        elif has_cyrillic(source):
            targets[key] = source
    return sources, targets


def export_locres(unreal_locres: Path, locres: Path, output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(
        [str(unreal_locres), "export", "-f", "csv", str(locres), "-o", str(output)],
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(f"UnrealLocres export failed for {locres}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Import the existing Dispatch locres translation into working JSON files.")
    parser.add_argument("--config", required=True)
    parser.add_argument("--workspace-root", default=".")
    args = parser.parse_args()

    workspace = Path(args.workspace_root).resolve()
    config_path = Path(args.config).resolve()
    config_text = config_path.read_text(encoding="utf-8")

    culture_folder = parse_psd1_value(config_text, "CultureFolder") or "ru"
    source_root = Path(parse_psd1_value(config_text, "SourceRoot"))
    translated_root = Path(parse_psd1_value(config_text, "ExistingTranslationRoot"))
    unreal_locres = Path(parse_psd1_value(config_text, "UnrealLocresPath") or workspace / "tools" / "UnrealLocres.exe")
    targets = parse_psd1_targets(config_text)

    if not targets:
        raise ValueError("No Targets found in config.")

    summary: list[str] = []
    for target in targets:
        source_locres = source_root / target / culture_folder / f"{target}.locres"
        translated_locres = translated_root / target / culture_folder / f"{target}.locres"
        if target == "OtherContent":
            source_locres = source_root / target / culture_folder / "OtherContent.locres"
            translated_locres = translated_root / target / culture_folder / "OtherContent.locres"
        if target == "Shared":
            source_locres = source_root / target / culture_folder / "Shared.locres"
            translated_locres = translated_root / target / culture_folder / "Shared.locres"

        if not source_locres.exists():
            raise FileNotFoundError(source_locres)
        if not translated_locres.exists():
            raise FileNotFoundError(translated_locres)

        source_copy = workspace / "source" / f"{target}.en.locres"
        shutil.copy2(source_locres, source_copy)

        source_csv = workspace / "tools" / "exports-source" / f"{target}.csv"
        translated_csv = workspace / "tools" / "exports-bg" / f"{target}.csv"
        export_locres(unreal_locres, source_locres, source_csv)
        export_locres(unreal_locres, translated_locres, translated_csv)

        source_rows = read_csv_rows(source_csv)
        translated_by_key = {row["key"]: row["source"] for row in read_csv_rows(translated_csv)}
        legacy_csv = translated_root / target / culture_folder / f"{target}.csv"
        if target == "OtherContent":
            legacy_csv = translated_root / target / culture_folder / "OtherContent.csv"
        if target == "Shared":
            legacy_csv = translated_root / target / culture_folder / "Shared.csv"
        legacy_sources, legacy_targets = load_legacy_translation(legacy_csv)

        rows = [
            {
                "key": row["key"],
                "source": legacy_sources.get(row["key"], row["source"]),
                "target": legacy_targets.get(row["key"], translated_by_key.get(row["key"], "")),
            }
            for row in source_rows
        ]

        write_json_rows(workspace / "working" / f"{target}.bg.json", rows)
        write_csv_rows(workspace / "working" / f"{target}.bg.csv", rows)

        filled = sum(1 for row in rows if row["target"].strip())
        summary.append(f"{target}: {filled}/{len(rows)}")

    print("Imported Dispatch targets:")
    for line in summary:
        print(f" - {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
