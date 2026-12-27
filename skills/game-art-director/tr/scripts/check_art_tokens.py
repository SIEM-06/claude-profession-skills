#!/usr/bin/env python3
"""Check that the art bible and the theme token file agree, and that the palette is readable.

Standard library only. Usage:
    python check_art_tokens.py docs/art-bible.md src/config/artTokens.ts [more token files...]

What it checks
1. Parity: every colour in the art bible's colour table exists in each token file with the same
   HEX value, matched by name (bgPrimary, bg_primary, bg-primary and BG_PRIMARY are the same name).
2. Text contrast (WCAG 2.x): every token whose name starts with "text" against every token whose
   name starts with "bg" or "surface" that is not a border. 4.5:1 is required for textPrimary;
   textMuted needs 4.5:1 too unless it is only used for large text (then 3:1, reported as a warning).
3. Non-text contrast: accent*, state* and focus* tokens against bgPrimary need 3:1 (WCAG 1.4.11),
   which is also a fair proxy for the grayscale value test (hue alone must not separate them).
4. Value ladder: prints the relative luminance of every token, sorted, so value tiers can be seen.

Exit code 1 on a parity error or a textPrimary failure; other findings are warnings.

The art bible's colour table must be a Markdown table whose first column is the semantic name in
backticks or plain text and which has a column holding a #RRGGBB value, e.g.
| `bgPrimary` | #1B1F2A | 60% canvas, never behind small text | T1 |
Token files may be CSS, TypeScript/JavaScript, GDScript or C#. Colours must be written as
#RRGGBB or #RRGGBBAA string literals next to their name (see the token templates).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HEX = r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b"
ROW_RE = re.compile(r"^\|\s*`?([A-Za-z][\w-]*)`?\s*\|(.*)$")
# name ... "#hex" on one line: CSS --name: #hex; TS name: '#hex'; GD const NAME := Color("#hex");
# C# public static readonly Color Name = Hex("#hex");
TOKEN_RE = re.compile(
    r"(?:--)?([A-Za-z_][\w-]*)\s*(?::=|=|:)\s*(?:[A-Za-z_][\w.]*\s*\(\s*)?[\"']?(" + HEX + r")"
)


def norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def parse_bible(text: str) -> dict[str, str]:
    colours: dict[str, str] = {}
    for line in text.splitlines():
        m = ROW_RE.match(line.strip())
        if not m:
            continue
        hexes = re.findall(HEX, m.group(2))
        if hexes:
            colours[m.group(1)] = hexes[0].upper()
    return colours


def parse_tokens(text: str) -> dict[str, str]:
    found: dict[str, str] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith(("//", "#", "/*", "*")) and not stripped.startswith("#" + "{"):
            # comment lines (GDScript comments start with '#', but a hex literal never starts a line)
            if not re.match(r"^" + HEX, stripped):
                continue
        for m in TOKEN_RE.finditer(line):
            found.setdefault(norm(m.group(1)), m.group(2).upper())
    return found


def lum(hex_value: str) -> float:
    h = hex_value.lstrip("#")[:6]
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    bible = parse_bible(Path(argv[0]).read_text(encoding="utf-8"))
    if not bible:
        print(f"error: no colour table rows with HEX values found in {argv[0]}")
        return 1
    errors = 0
    warnings = 0

    print(f"Art bible: {len(bible)} colours")
    for token_path in argv[1:]:
        tokens = parse_tokens(Path(token_path).read_text(encoding="utf-8"))
        missing, wrong = [], []
        for name, value in bible.items():
            got = tokens.get(norm(name))
            if got is None:
                missing.append(name)
            elif got[:7] != value[:7] or (len(got) > 7 and len(value) > 7 and got != value):
                wrong.append(f"{name}: bible {value}, file {got}")
        status = "OK" if not (missing or wrong) else "MISMATCH"
        print(f"\nParity with {token_path}: {status}")
        for n in missing:
            print(f"  error: {n} is in the art bible but not in the token file")
        for w in wrong:
            print(f"  error: {w}")
        errors += len(missing) + len(wrong)

    names = {norm(n): (n, v) for n, v in bible.items()}
    texts = [(n, v) for k, (n, v) in names.items() if k.startswith("text")]
    grounds = [(n, v) for k, (n, v) in names.items()
               if (k.startswith("bg") or k.startswith("surface")) and "border" not in k]
    print("\nText contrast (WCAG 2.x, 4.5:1 normal text, 3:1 large text)")
    for tn, tv in texts:
        for gn, gv in grounds:
            r = contrast(tv, gv)
            primary = norm(tn) == "textprimary"
            if r >= 4.5:
                mark = "ok"
            elif r >= 3.0:
                mark = "large text only"
                if primary:
                    errors += 1
                    mark = "FAIL (textPrimary needs 4.5)"
                else:
                    warnings += 1
            else:
                mark = "FAIL"
                if primary:
                    errors += 1
                else:
                    warnings += 1
            print(f"  {tn:<16} on {gn:<16} {r:5.2f}:1  {mark}")

    bg = names.get("bgprimary")
    if bg:
        print("\nNon-text contrast against bgPrimary (3:1, also the grayscale value test)")
        for k, (n, v) in names.items():
            if k.startswith(("accent", "state", "focus", "player", "enemy", "hazard", "pickup")):
                r = contrast(v, bg[1])
                ok = r >= 3.0
                warnings += 0 if ok else 1
                print(f"  {n:<16} {r:5.2f}:1  {'ok' if ok else 'too close in value: separate by lightness, not hue'}")

    print("\nValue ladder (relative luminance, dark to light)")
    for n, v in sorted(bible.items(), key=lambda kv: lum(kv[1])):
        print(f"  {lum(v):.3f}  {v}  {n}")

    print(f"\n{'FAILED' if errors else 'PASSED'}: {errors} errors, {warnings} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
