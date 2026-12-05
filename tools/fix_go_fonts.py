#!/usr/bin/env python3
"""Add empty, zero-width glyphs for invisible characters to the Go fonts.

The Go fonts have no glyph for the zero-width space (U+200B) and its kin.
Dolphin, and the desktop icons, put a zero-width space after "_" and "." so
that long file names can break there; with no glyph for it, Qt takes the
character from a fallback font, and a line that holds one gets that font's
height: almost twice the line spacing of Go (about 35 px instead of 20 px at
13 pt). An empty glyph of zero width for each invisible character keeps the
whole line in Go.

Found and first fixed by Saulo Popov Zambiasi; this is his script, kept for
the next versions of the Go fonts.

Usage:
    python3 tools/fix_go_fonts.py <output folder> <font.ttf>...
    python3 tools/fix_go_fonts.py fonts/Go fonts/Go/*.ttf     # in place

A character that already has a glyph is left alone, so running the script
twice changes nothing. The font's date is kept, so the same input always
gives the same bytes.

Needs fontTools (pip install fonttools, or the python3-fonttools package).

SPDX-FileCopyrightText: 2026 Saulo Popov Zambiasi <saulo.popov.zambiasi@ufsc.br>
SPDX-License-Identifier: GPL-3.0-or-later
"""
import os
import shutil
import sys

from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

INVISIBLE = [
    0x200B,  # zero width space
    0x200C,  # zero width non-joiner
    0x200D,  # zero width joiner
    0x2028,  # line separator
    0x2029,  # paragraph separator
    0x2060,  # word joiner
    0xFEFF,  # zero width no-break space
]


def fix(path, output):
    # lazy=False reads the whole font now, so it can be saved over itself.
    font = TTFont(path, lazy=False, recalcTimestamp=False)
    order = list(font.getGlyphOrder())
    unicode_tables = [t for t in font["cmap"].tables if t.isUnicode()]
    empty = TTGlyphPen(None).glyph()
    added = []
    for cp in INVISIBLE:
        if any(cp in t.cmap for t in unicode_tables):
            continue
        name = f"uni{cp:04X}"
        font["glyf"][name] = empty
        font["hmtx"][name] = (0, 0)
        order.append(name)
        for t in unicode_tables:
            t.cmap[cp] = name
        added.append(f"U+{cp:04X}")
    target = os.path.join(output, os.path.basename(path))
    if not added:
        if os.path.abspath(target) != os.path.abspath(path):
            shutil.copyfile(path, target)
        print(os.path.basename(path), "-> nothing to add")
        return
    font.setGlyphOrder(order)
    for tag in ("hdmx", "LTSH"):   # per-glyph tables that would no longer match
        if tag in font:
            del font[tag]
    font.save(target)
    print(os.path.basename(path), "->", ", ".join(added))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__.split("\n\n")[2])
    output = sys.argv[1]
    os.makedirs(output, exist_ok=True)
    for path in sys.argv[2:]:
        fix(path, output)


if __name__ == "__main__":
    main()
