#!/usr/bin/env python3
"""Validate docs/asset-manifest.json against the studio protocol (manifest version 1).

Standard library only. Usage:
    python validate_manifest.py [path/to/asset-manifest.json] [--project-root DIR] [--check-files]

Exit code 0 when valid (warnings allowed), 1 when there are errors.
--check-files also warns about `imported` / `procedural-live` entries whose path does not exist.
Godot `res://` paths are resolved against the project root.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

OWNERS = {
    "game-art-director",
    "game-ui-implementer",
    "game-2d-asset-forge",
    "game-3d-pipeline",
    "game-tech-artist",
}
STATUSES = {
    "procedural-live",
    "awaiting-raster",
    "awaiting-model",
    "imported",
    "stale",
    "deprecated",
}
ARRAYS = ["sprites", "models3d", "uiScreens", "shaders", "vfx"]
REQUIRED_TOP = ["manifestVersion", "engine", "styleVersion", "tokenFile"]
ID_RE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")


def resolve(path: str, root: Path) -> Path:
    if path.startswith("res://"):
        return root / path[len("res://"):]
    return root / path


def validate(data: dict, root: Path, check_files: bool) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(data, dict):
        return ["top level must be a JSON object"], warnings

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"missing top-level field '{key}'")
    if data.get("manifestVersion") not in (None, 1):
        errors.append(f"manifestVersion {data.get('manifestVersion')!r} is not supported (expected 1)")

    style = data.get("styleVersion")
    if style is not None and (not isinstance(style, int) or style < 1):
        errors.append("styleVersion must be a positive integer")
        style = None

    grid = data.get("pixelGrid")
    if grid is not None and (not isinstance(grid, int) or grid <= 0):
        errors.append("pixelGrid must be a positive integer or null")

    res = data.get("targetResolution")
    if res is not None and not (
        isinstance(res, list) and len(res) == 2 and all(isinstance(v, int) and v > 0 for v in res)
    ):
        errors.append("targetResolution must be [width, height] in positive integers")

    seen: dict[str, str] = {}
    for name in ARRAYS:
        items = data.get(name, [])
        if not isinstance(items, list):
            errors.append(f"'{name}' must be an array")
            continue
        for i, item in enumerate(items):
            where = f"{name}[{i}]"
            if not isinstance(item, dict):
                errors.append(f"{where} must be an object")
                continue
            for field in ("id", "owner", "status", "path", "styleVersion"):
                if field not in item:
                    errors.append(f"{where} missing '{field}'")
            aid = item.get("id")
            if isinstance(aid, str):
                where = f"{name}/{aid}"
                if not ID_RE.match(aid):
                    errors.append(f"{where}: id must be snake_case")
                if aid in seen:
                    errors.append(f"{where}: duplicate id (also in {seen[aid]})")
                seen[aid] = name
            if item.get("owner") not in OWNERS and "owner" in item:
                errors.append(f"{where}: unknown owner {item.get('owner')!r}")
            status = item.get("status")
            if status not in STATUSES and "status" in item:
                errors.append(f"{where}: unknown status {status!r}")
            sv = item.get("styleVersion")
            if isinstance(sv, int) and isinstance(style, int):
                if sv > style:
                    errors.append(f"{where}: styleVersion {sv} is newer than the manifest's {style}")
                elif sv < style and status not in ("stale", "deprecated"):
                    warnings.append(f"{where}: made for style {sv}, current is {style}; mark it stale or update it")
            if status in ("awaiting-raster", "awaiting-model") and not item.get("fallback") and name == "models3d":
                warnings.append(f"{where}: awaiting a model but no 'fallback' recorded")
            if name == "sprites" and data.get("pixelGrid") and item.get("filter") == "linear":
                warnings.append(f"{where}: linear filtering in a pixel-art project")
            if check_files and status in ("imported", "procedural-live") and isinstance(item.get("path"), str):
                if not resolve(item["path"], root).exists():
                    warnings.append(f"{where}: path {item['path']} does not exist")

    reqs = data.get("requests", [])
    if not isinstance(reqs, list):
        errors.append("'requests' must be an array")
    else:
        for i, r in enumerate(reqs):
            if not isinstance(r, dict) or not {"from", "to", "what"} <= set(r):
                errors.append(f"requests[{i}] needs from, to and what")
                continue
            for k in ("from", "to"):
                if r[k] not in OWNERS and r[k] != "user":
                    errors.append(f"requests[{i}]: unknown {k} {r[k]!r}")
            if r.get("status", "open") == "open":
                warnings.append(f"open request {r['from']} -> {r['to']}: {r['what']}")

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("manifest", nargs="?", default="docs/asset-manifest.json")
    ap.add_argument("--project-root", default=None, help="defaults to the manifest's parent's parent")
    ap.add_argument("--check-files", action="store_true")
    args = ap.parse_args(argv)

    path = Path(args.manifest)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"error: {path} not found", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"error: {path} is not valid JSON: {exc}", file=sys.stderr)
        return 1

    root = Path(args.project_root) if args.project_root else path.resolve().parent.parent
    errors, warnings = validate(data, root, args.check_files)
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    counts = {n: len(data.get(n, []) or []) for n in ARRAYS} if isinstance(data, dict) else {}
    print(f"{'INVALID' if errors else 'OK'}: {sum(counts.values())} assets {counts}, "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
