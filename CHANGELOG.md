# Changelog

FreeLook was built in a single long session on 2026-11-25, in small
versions, each one tested on a real Plasma 6.8 session before the next.

## Unreleased

- Install: the build needs `make` too, which some distributions do not ship
  with the compiler (on Arch it comes in `base-devel`). The README lists it,
  and install.sh now checks for it and says so, instead of a bare "The build
  failed". Found thanks to a report on the KDE Store, and tested in an Arch
  container.
- Gallery: no deprecated `QApplication::fontMetrics()`.

## 0.10 (2026-12-24)

- Window decoration: the window with the focus has its title framed between
  two black lines, each with a light line on the inside, as in OpenWindows;
  other windows keep the title loose. The title bar is 2 px taller to give
  the buttons some air inside that band.
- Application style: icon-only (square) buttons are boxes with slightly
  rounded corners, lit on the top and left, instead of circles.
- Plasma style: the dialog background declares (zero) insets, as Breeze
  does; without them the header of pop-ups such as the volume applet made
  Plasma log a binding loop.
- Plasma style: radio buttons of Plasma widgets (the output device in the
  volume pop-up, for instance) are OPEN LOOK exclusive settings, a raised
  rectangle that sinks with a black mark when chosen, instead of Breeze's
  round ones.
- Plasma style: switches as in the GTK theme, a sunken bar that turns dark
  when on and a raised block like the drag box of the sliders.
- Cursor theme: original pointers in the OPEN LOOK spirit, black shapes with a
  white outline (a slim arrow, an I-beam, a stopwatch while busy, two-headed
  arrows for resizing, a four-way arrow for moving). SVG cursors for Plasma 6
  plus Xcursor files for X11 programs, installed in `~/.icons` (where
  Plasma's pointer settings look); the global theme sets them.
- FreeLook Night, first part: an amber color scheme ("retro terminal at
  night", base #423b33 with cream text), the application style and the
  window decoration now derive their light relief from the base color on dark
  palettes, and the wallpaper has a night variant (a deep teal gradient) that
  Plasma picks when the color scheme is dark.
- FreeLook Night, second part: a night Plasma style (the same drawings with a
  soft amber relief and black outlines, instead of white relief and cream
  outlines), and the FreeLook Night global theme. In *Global Theme >
  Configure* (or the brightness and color applet), choose FreeLook as the
  light theme and FreeLook Night as the dark one to switch between them. The
  "Workspace" button picture follows the color scheme where Plasma recolors
  it. The GTK theme comes next.
- Window decoration: the buttons redraw when the colors change, so switching
  between FreeLook and FreeLook Night keeps them right on open windows.
- Experimental panels: `top-windows-kickoff`, the same top bar with Kickoff,
  whose "Workspace" text label follows the color scheme.
- Experimental panels: the "Workspace ▽" button has its own colors, the deep
  teal of the night wallpaper with cream text, since Kicker does not recolor
  its picture. It stands out on the day and the night panels alike, without
  pulling the eye all the time.
- Application style: on dark palettes the outlines are nearly black (the
  same as the night Plasma style and GTK theme), so buttons, check boxes and
  the elevator no longer fade into the background at night. The test gallery
  takes `--night` to show the style with the FreeLook Night palette.
- FreeLook Night global theme: the preview is a real screenshot of the night
  desktop (Dolphin, KCalc and Konsole with FreeLook Amber).
- Splash screen: an OPEN LOOK notice window over the wallpaper, titled
  FreeLook, with a stopwatch (the OPEN LOOK "please wait" sign) whose long
  hand turns while the short one marks the stage, the name of the current
  stage (in English or Portuguese) and a progress bar. One `Splash.qml`
  follows the color scheme, so it serves FreeLook and FreeLook Night;
  `uninstall.sh` sets the Breeze splash back.
- Panels: the FreeLook global themes carry a desktop layout (the top-windows
  bar), so applying FreeLook with *Desktop and window layout* builds the
  Workspace panel, as Breeze builds its own. The top bars are 38 px high.
- Panels: `freelook-panels`, installed in `~/.local/bin`, saves, loads, lists
  and removes panel layouts by name, switches to the FreeLook layouts, and
  imports saved panels kept elsewhere. Loading keeps the current wallpaper:
  it reads each screen's wallpaper through Plasma's scripting interface before
  restarting Plasma and sets it again afterwards, whatever wallpaper the saved
  panels had. Its interface follows a script Saulo already used. The copies
  made before a layout switch go to `auto/` (the last five are kept) and stay
  out of the list unless asked for (`list --all`).
  `tools/try-panel.sh` now calls it.
- Fonts: the global themes no longer set fonts. They set Go at size 10, so
  applying FreeLook, and every automatic switch between day and night,
  brought everyone's font size back to 10, a barrier for anyone who needs
  larger text (found by Saulo, whose text kept shrinking). `install.sh
  --apply` now changes only the font families to Go, Go Mono and bold Go, and
  `uninstall.sh` changes them back to Noto Sans and Hack; both keep every
  size.
- Fonts: the Go fonts get empty, zero-width glyphs for the zero width space
  (U+200B) and six other invisible characters. Dolphin and the desktop icons
  put a zero-width space after "_" and "." to break long file names; Go had no
  glyph for it, so Qt took it from a fallback font and those lines got almost
  twice the line spacing. Found, diagnosed and fixed by Saulo, with his
  script, now `tools/fix_go_fonts.py`; the license is unchanged and
  `fonts/Go/README.md` records the change.
- Konsole: the FreeLook Amber color scheme, in the spirit of the amber
  phosphor terminals. To stay retro without becoming flat, its colors are
  all amber, from deep orange to cream, and tell things apart by brightness,
  which also helps color-blind and dyslexic readers.
- GTK 3 theme: FreeLook Night. GTK 3 loads `gtk-dark.css` when Plasma
  prefers a dark theme; the generator writes it from `gtk.css` with the night
  palette and night pictures, so there is one CSS to maintain. All colors of
  `gtk.css` are now in its palette block, and the progress bar fill uses the
  selection color (the same gray by day, visible at night). GTK programs
  switch when reopened; Firefox follows at once.

- Window decoration: the title bars follow the switch between day and night
  ([issue #1](https://github.com/saulopz/freelook-kde/issues/1)). KWin creates
  a window's palette only when something first asks for it, and only then
  does the window tell its decoration that the color scheme changed. Breeze
  asks while painting; Aurorae listens for the change but never asks, so a
  title bar kept the colors it had when the window opened, until something
  else asked: the window operations menu (a right click on the title bar), or
  a while with another decoration. The decoration now asks once, through a
  binding to the window's palette. Found thanks to Saulo's observation that a
  right click on a title bar made that window follow the theme.

Known issues:

- An earlier report of Konsole's menu bar keeping the old colors with the
  FreeLook application style could not be reproduced after rebuilding the
  style.

## 0.9 (2026-11-26)

- GTK 3 theme with the same look as the Qt style: oblong buttons with the
  default ring, underlined text fields, numeric fields with raised boxes,
  combo boxes as menu buttons, the overflowing check mark, rectangular
  exclusive settings, tabs as exclusive settings, sliders with a drag box,
  menus where the chosen item sinks in, menu bar entries as menu buttons, and
  a scroll bar elevator marked with ▲ and ▼.
- `install.sh --apply` also switches GTK programs to FreeLook;
  `uninstall.sh` switches them back to Breeze.
- The session file turns GTK 3 overlay scroll bars off.
- Experimental panel layouts (`plasma/panels/`, tried with
  `tools/try-panel.sh`): a "Workspace ▽" menu (Kicker, opening on the
  favorites), a "Janelas ▽" window menu or task buttons, at the top, on the
  right, or both. Backs up the current panels and restores them.
  The clock and weather widgets keep the settings of your own panels.
  Kicker in Plasma 6.8 has no text label, so its button is a picture of an
  OPEN LOOK "Workspace ▽" menu button.
- Fonts: the Go family by Bigelow & Holmes (the designers of Lucida),
  installed with the theme; the global theme sets Go for the interface, Go
  Bold for window titles and Go Mono for fixed width. `uninstall.sh` puts
  the Plasma default fonts back if Go is in use.
- Plasma style: menu bar entries (global menu, window list) drawn as a
  raised box, sunken while open, instead of Breeze's highlight, which came
  out black. (A first version with round ends made the window list resize
  in a loop, with plasmashell at 200% CPU.)
- `install.sh --no-style` no longer drops the Qt plugin path from the
  session file when the style was installed before.
- Application style: rows of lists and trees have some air (Dolphin's places
  panel was cramped, icons touching each other).
- Application style: Plasma's own menus (desktop context menu, panel menus)
  are gray too; Plasma hands them a palette with a white window color.
- GIMP 3 (with its "System" theme): the icon tabs of the docks get room
  again.

## 0.8 (2026-11-26)

- Tabs drawn as an OPEN LOOK exclusive setting: raised rectangles side by
  side sharing a single line, the current one sunken with a black outline,
  and the page in a plain frame just below. (OPEN LOOK itself had no tabs;
  property windows used a "Category" menu button.)
- Tab close button: a thin black "x" without color, which gets a raised box
  under the mouse and sinks while pressed.
- Numeric fields (spin boxes): the number on an underline and two raised
  boxes side by side, [▲][▼]; the arrow at a limit is grayed out. The
  "+ −" variant is supported too.
- Combo boxes: an oblong menu button with a hollow triangle. Editable combo
  boxes: underlined text with an abbreviated menu button, like "Mail File: [▽]".
- Every text field, inside spin boxes and combo boxes too, now sits on the
  window gray instead of a white box.
- Sliders: a recessed bar filled in dark gray from the minimum to a raised
  drag box, which sinks while it is dragged; thin tick marks.
- Menus: a raised gray panel with a dark outline; the item under the pointer
  sinks in instead of turning into a colored bar; etched separators.
- Menu bar entries drawn as OPEN LOOK menu buttons, "File ▽", sunken while
  their menu is open.

## 0.7

- Global theme (`org.freelook.desktop`): applies the color scheme, the
  application style, the Plasma style, the window decoration, the title bar
  button layout and the border size in one step.
- Wallpaper package with the OpenWindows blue (`#40a0c0`).
- Code base translated to English; Portuguese kept for user-facing names
  (`pt_BR` translations) and in `LEIAME.md`.
- `install.sh` (builds the style and installs it only if its checks pass),
  `uninstall.sh` (switches back to Breeze first if FreeLook is in use) and
  `clean.sh`.
- The first SVG decoration moved to `extras/aurorae-classic`.

## 0.6

- Plasma style: panel, menus, tooltips and widgets with the OPEN LOOK
  pop-up frame, oblong buttons, underlined search field, sunken selection.
- Corner arcs drawn as filled rings, so the 9-piece frames line up without
  seams.

## 0.5

- Underlined text fields, without a box; the line gets thicker on focus.

## 0.4

- Application style in C++ (a Qt 6 `QStyle` on top of Fusion): oblong
  buttons with a default ring, hollow arrows, check marks that overflow
  their box, rectangular exclusive settings and the elevator scroll bar,
  with the arrows inside the elevator and anchors at both ends.
- Test gallery that simulates clicks on the elevator.
- 0.4.1 and 0.4.2: the elevator stays gray in Kirigami QML lists, whose
  local palette is all white.

## 0.3

- Title bar buttons follow the title font size.
- 0.3.1: glyphs back to thin 1 px strokes, snapped to the pixel grid.

## 0.2

- Window decoration rewritten in QML, which allows the real OPEN LOOK
  L-shaped corners: as thick as the border, with longer arms, raised and
  lit from the top left.
- The window menu button behaves like in olwm: left click minimizes,
  right click opens the window menu.
- QML test harness that runs the decoration outside KWin.

## 0.1

- First window decoration, as an SVG Aurorae theme, and the color scheme
  measured from an OpenWindows 3 screenshot.

## Before 0.1

- Saulo's first attempt: a Kvantum theme also called FreeLook, mixing
  OPEN LOOK and CDE. It showed that the theme needed a single, consistent
  design language, which became the starting point of this project.
