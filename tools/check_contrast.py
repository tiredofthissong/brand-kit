"""Check the Ben Breaux brand colours against WCAG 2.x contrast minimums.

Usage (Python 3.8+, no packages needed), from the kit's root folder:
    python3 tools/check_contrast.py
    python3 tools/check_contrast.py "#9A5A2E" "#FAF7F2"   # check any one pair

Reads tokens/tokens.json. 4.5:1 for text, 3:1 for control edges, focus and icons.
"""
import json
import pathlib
import sys


def luminance(hex_colour):
    h = hex_colour.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# (foreground, background, minimum)
CHECKS = [
    ("fg", "bg", 4.5), ("fg", "surface", 4.5),
    ("muted", "bg", 4.5), ("muted", "surface", 4.5),
    ("accent_strong", "bg", 4.5), ("accent_strong", "surface", 4.5),
    ("btn_fg", "btn", 4.5),
    ("accent", "bg", 3.0), ("accent", "surface", 3.0), ("focus", "bg", 3.0),
]


def main():
    if len(sys.argv) == 3:
        r = ratio(sys.argv[1], sys.argv[2])
        print(f"{sys.argv[1]} on {sys.argv[2]}: {r:.2f}  text {'pass' if r >= 4.5 else 'FAIL'}, non-text {'pass' if r >= 3 else 'FAIL'}")
        return 0
    root = pathlib.Path(__file__).resolve().parent.parent
    colours = json.loads((root / "tokens" / "tokens.json").read_text())["color"]
    failed = 0
    for mode in ("light", "dark"):
        pal = colours[mode]
        for fg, bg, need in CHECKS:
            r = ratio(pal[fg], pal[bg])
            ok = r >= need
            failed += not ok
            print(f"{'pass' if ok else 'FAIL'}  {mode:5} {fg:13} on {bg:8} {r:5.2f}  (needs {need})")
    print("All clear." if not failed else f"{failed} problem(s).")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
