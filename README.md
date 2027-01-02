# AS3K-emu

An emulator of the AlphaSmart 3000, built on MAME with a GTK front end.

This project reimplements the AlphaSmart 3000's hardware (Motorola
DragonBall-EZ / MC68328, flash, NVRAM, cartridge bus, serial, and the
HD44780-family LCD) as a MAME skeleton driver, plus a GTK3 application that
wraps it with menus, ROM-building tools, and SmartApplet test tooling.

ROMs and firmware are not included and must be supplied by the user.
AlphaSmart is a trademark of its owner. This project is not affiliated with
or endorsed by them.

## Layout

- `src/driver/` — the MAME driver (`alphasma3k.cpp`) and its companion
  USB-IP include (`as3k_usbip.inc`).
- `src/core/` — the MAME device files changed for this machine (MC68EZ328
  processor and Intel 28F008B3 Flash).
- `src/frontend/` — the GTK3 front end, ROM-builder/applet-test backend and
  CLI/GUI tools, including `as2k_ui_reference.py`: AS3K intentionally shares
  the same window/menu/LCD-presentation shell used by this project's AS2K
  Emulator (see [SamDelorean/AS2K-Emulator](https://github.com/SamDelorean/AS2K-Emulator)),
  so the two front ends stay consistent.
- `scripts/` — thin launchers for the stable, diagnostic, ROM-builder,
  general-UI, and applet-test entry points.
- `tests/` — backend unit tests.
- `docs/` — build notes, ROM provenance, and the project's reverse-engineering
  research log.

## Installing

See `docs/INSTALL.md`.

## Building

See `docs/BUILDING.md`.

## License

GPL-2.0-or-later overall (see `LICENSE`), following MAME's own licensing
convention. `src/driver/alphasma3k.cpp` keeps its original BSD-3-Clause
header, matching MAME's per-driver licensing.
