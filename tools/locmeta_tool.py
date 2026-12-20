from __future__ import annotations

import argparse
import struct
from pathlib import Path


MAGIC = bytes([0x4F, 0xEE, 0x4C, 0xA1, 0x68, 0x48, 0x55, 0x83, 0x6C, 0x4C, 0x46, 0xBD, 0x70, 0xDA, 0x50, 0x7C])


def read_ue_ascii_string(data: bytes, offset: int) -> tuple[str, int]:
    (length,) = struct.unpack_from("<i", data, offset)
    offset += 4
    if length <= 0:
        return "", offset
    raw = data[offset : offset + length]
    offset += length
    return raw.rstrip(b"\0").decode("ascii"), offset


def write_ue_ascii_string(value: str) -> bytes:
    encoded = (value + "\0").encode("ascii")
    return struct.pack("<i", len(encoded)) + encoded


def parse_locmeta(path: Path) -> dict[str, object]:
    data = path.read_bytes()
    if data[:16] != MAGIC:
        raise ValueError(f"Unsupported locmeta magic: {path}")
    offset = 16
    version = data[offset]
    offset += 1
    native_culture, offset = read_ue_ascii_string(data, offset)
    native_resource, offset = read_ue_ascii_string(data, offset)
    (count,) = struct.unpack_from("<I", data, offset)
    offset += 4
    cultures: list[str] = []
    for _ in range(count):
        culture, offset = read_ue_ascii_string(data, offset)
        cultures.append(culture)
    return {
        "version": version,
        "native_culture": native_culture,
        "native_resource": native_resource,
        "cultures": cultures,
    }


def write_locmeta(path: Path, meta: dict[str, object]) -> None:
    cultures = list(meta["cultures"])
    output = bytearray(MAGIC)
    output.append(int(meta["version"]))
    output.extend(write_ue_ascii_string(str(meta["native_culture"])))
    output.extend(write_ue_ascii_string(str(meta["native_resource"])))
    output.extend(struct.pack("<I", len(cultures)))
    for culture in cultures:
        output.extend(write_ue_ascii_string(culture))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(bytes(output))


def command_add_culture(args: argparse.Namespace) -> int:
    meta = parse_locmeta(Path(args.input))
    cultures = list(meta["cultures"])
    if args.culture not in cultures:
        cultures.append(args.culture)
    meta["cultures"] = cultures
    write_locmeta(Path(args.output), meta)
    print(f"Wrote locmeta with {len(cultures)} cultures: {args.output}")
    return 0


def command_info(args: argparse.Namespace) -> int:
    meta = parse_locmeta(Path(args.input))
    print(f"native_culture: {meta['native_culture']}")
    print(f"native_resource: {meta['native_resource']}")
    print("cultures:")
    for culture in meta["cultures"]:
        print(f" - {culture}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Read and update Unreal locmeta culture lists.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    info = subparsers.add_parser("info")
    info.add_argument("--input", required=True)
    info.set_defaults(func=command_info)

    add = subparsers.add_parser("add-culture")
    add.add_argument("--input", required=True)
    add.add_argument("--output", required=True)
    add.add_argument("--culture", required=True)
    add.set_defaults(func=command_add_culture)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
