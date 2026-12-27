#!/usr/bin/env python3
"""Turn ASCII pixel art into PNG sprites and sprite sheets. Standard library only.

Input is a small JSON file:

{
  "palette": { ".": null, "o": "#1C1B2E", "s": "#F2B544", "d": "#B9772E", "h": "#FFE08A" },
  "frames": {
    "idle_0": ["..oooo..", ".ossss o", ...],
    "idle_1": [...]
  },
  "animations": { "idle": ["idle_0", "idle_1"] }     (optional; default: all frames in order)
}

Every frame must have the same width and height. "." or any key mapped to null is transparent.
Palette values are #RRGGBB or #RRGGBBAA.

Usage:
    python ascii_to_png.py sprite.json out_dir/ [--scale 1] [--sheet] [--name hero]

Writes one PNG per frame (out_dir/<frame>.png), and with --sheet one horizontal strip per
animation (out_dir/<name>_<animation>.png) plus out_dir/<name>_sheet.json describing cell size,
frame counts and the bottom-centre pivot. Use --scale only for previews; ship at scale 1 and let
the engine scale with nearest filtering.
"""
from __future__ import annotations

import argparse
import json
import struct
import sys
import zlib
from pathlib import Path


def parse_colour(value: str | None) -> tuple[int, int, int, int]:
    if value is None:
        return (0, 0, 0, 0)
    h = value.lstrip("#")
    if len(h) not in (6, 8):
        raise ValueError(f"bad colour {value!r}")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) if len(h) == 8 else 255
    return (r, g, b, a)


def write_png(path: Path, pixels: list[list[tuple[int, int, int, int]]]) -> None:
    height = len(pixels)
    width = len(pixels[0]) if height else 0
    raw = bytearray()
    for row in pixels:
        raw.append(0)  # filter type None
        for px in row:
            raw.extend(px)

    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))  # 8-bit RGBA
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


def render(rows: list[str], palette: dict[str, tuple[int, int, int, int]], scale: int) -> list[list[tuple[int, int, int, int]]]:
    out = []
    for row in rows:
        line = []
        for ch in row:
            if ch not in palette:
                raise KeyError(f"character {ch!r} is not in the palette")
            line.extend([palette[ch]] * scale)
        out.extend([list(line) for _ in range(scale)])
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="ASCII pixel art to PNG")
    ap.add_argument("spec")
    ap.add_argument("out_dir")
    ap.add_argument("--scale", type=int, default=1)
    ap.add_argument("--sheet", action="store_true")
    ap.add_argument("--name", default=None)
    args = ap.parse_args(argv)

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    palette = {k: parse_colour(v) for k, v in spec["palette"].items()}
    palette.setdefault(".", (0, 0, 0, 0))
    frames: dict[str, list[str]] = spec["frames"]
    if not frames:
        print("error: no frames", file=sys.stderr)
        return 1

    sizes = {(len(rows[0]), len(rows)) for rows in frames.values()}
    widths_ok = all(len(r) == len(rows[0]) for rows in frames.values() for r in rows)
    if len(sizes) != 1 or not widths_ok:
        print(f"error: all frames and rows must share one size, found {sorted(sizes)}", file=sys.stderr)
        return 1
    (w, h), = sizes

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rendered = {name: render(rows, palette, args.scale) for name, rows in frames.items()}
    for name, px in rendered.items():
        write_png(out / f"{name}.png", px)

    if args.sheet:
        base = args.name or Path(args.spec).stem
        anims = spec.get("animations") or {"all": list(frames)}
        meta = {"cell": [w * args.scale, h * args.scale], "pivot": "bottom-center", "animations": {}}
        for anim, names in anims.items():
            strip = []
            for y in range(h * args.scale):
                row = []
                for n in names:
                    row.extend(rendered[n][y])
                strip.append(row)
            file = f"{base}_{anim}.png"
            write_png(out / file, strip)
            meta["animations"][anim] = {"file": file, "frames": len(names)}
        (out / f"{base}_sheet.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    print(f"wrote {len(rendered)} frames of {w}x{h} px (scale {args.scale}) to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
