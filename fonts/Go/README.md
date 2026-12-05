# Go fonts

The Go font family, created by the Bigelow & Holmes type foundry (the
designers of Lucida, the typeface of OpenWindows) for the Go project.
FreeLook uses it as a free relative of the OpenWindows look.

- Source: https://go.googlesource.com/image (folder `font/gofont/ttfs`)
- More: https://go.dev/blog/go-fonts
- License: BSD 3-Clause, in [LICENSE](LICENSE). Copyright (c) 2016 Bigelow & Holmes Inc.

## Modification

The files are Go 2.010 with one change: an empty glyph, of zero width, for
seven invisible characters the fonts lacked: U+200B (zero width space),
U+200C, U+200D, U+2028, U+2029, U+2060 and U+FEFF. Nothing else is changed:
the drawings, metrics, hinting and names are the original ones.

Why: Dolphin, and the desktop icons, put a zero-width space after "_" and "."
so that long file names can break there. With no glyph for it, Qt took that
character from a fallback font, and the line that held it got that font's
height: in Dolphin, names broken after "_" or "." had almost twice the line
spacing (about 35 px instead of 20 px, Go at 13 pt). Found and fixed by Saulo
Popov Zambiasi.

The change is made by [`tools/fix_go_fonts.py`](../../tools/fix_go_fonts.py),
to apply it again to a new version of the fonts:

```sh
python3 tools/fix_go_fonts.py fonts/Go fonts/Go/*.ttf
```

The license is unchanged, and the modified files are not endorsed by Google,
the Go project or Bigelow & Holmes. `install.sh` copies the fonts to
`~/.local/share/fonts/FreeLook/`.
