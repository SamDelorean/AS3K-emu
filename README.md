# AS3K-emu

An emulator for the AlphaSmart 3000 portable word processor. It is built on
[MAME](https://www.mamedev.org/) and wrapped in a small GTK window with a
menu bar, an LCD view and on-screen function keys.

AS3K runs the original System 3 firmware on an emulated MC68EZ328 CPU with
the two-controller 40x4 LCD, the keyboard matrix, battery-backed RAM and the
Flash memory that holds the SmartApplets.

## Install

Download the package for your platform from the
[Releases](../../releases) page, check it against the `.sha256` file, then:

```sh
tar xzf as3k-1.0-linux-arm64.tar.gz
cd as3k-1.0-linux-arm64
./install.sh            # installs to /usr/local (uses sudo if needed)
./install.sh ~/.local   # or install for the current user only
```

Run `as3k` or start **AS3K Emulator** from the application menu.

| Platform                    | Status      |
| --------------------------- | ----------- |
| Linux arm64                 | Available   |
| Linux ARMv7 (musl)          | Available, built for one specific tablet |
| Linux x86_64                | In progress |
| Windows x86_64              | Planned     |

Requirements: Python 3, PyGObject with GTK 3 (`python3-gi`, `gir1.2-gtk-3.0`)
and SDL2.

## Files you must provide

ROMs and firmware are not distributed with AS3K and are your responsibility.
Place these files in `~/.config/as3k/roms/`:

| File                           | Contents                                  | Size          |
| ------------------------------ | ----------------------------------------- | ------------- |
| `asma3ksw/os3k_min_writer.bin` | System 3 with AlphaWord Plus, Flash image | 1048576 bytes |
| `ks0066.zip`                   | KS0066 F05 LCD character ROM (`ks0066_f05.bin`) | 4096 bytes inside the zip |

The checksums are in [docs/provenance.md](docs/provenance.md). Another
System 3 image can be opened from the menu (**Archivo > Abrir ROM...**).

The first start with a new ROM shows the original firmware message about an
unexpected data change, because the battery-backed memory is still empty.

## Using the emulator

The menus are in Spanish in version 1.0.

| Menu                          | Items                                                             |
| ----------------------------- | ----------------------------------------------------------------- |
| Archivo (File)                | Open ROM, save screenshot, record the LCD to video, quit          |
| Máquina (Machine)             | Reset, PC connected, printer connected                            |
| Ver (View)                    | LCD scale 100, 200 or 300 %, full screen                          |
| Herramientas (Tools)          | ROM builder, applet test                                          |
| Configuración (Settings)      | Show working folders                                              |
| Ayuda (Help)                  | Keyboard shortcuts, about                                         |

On the host keyboard, F1 to F8 select the files, F9 is Print, F10 Spell
Check, F11 Find and F12 Send.

- **Documents** are kept when the window closes, separately for each ROM, in
  `~/.local/share/as3k/`.
- **ROM builder** (`as3k-rom-builder`) makes a new Flash image from a base ROM
  and the SmartApplets you choose. It never changes the original files.
- **Applet test** (`as3k-applet-test`) runs one SmartApplet in a temporary
  session that is discarded when it closes.
- **PC connected**: the text of Send is captured and can be saved to a file.
- **Printer connected**: the output of Print is sent to a CUPS queue named
  `AlphaSmart_PDF`, which must already exist.
- **Recording** needs `ffmpeg`.

## Known limits

- The infrared and Macintosh (ADB) connections are not finished.
- Sending long documents to the PC has not been fully verified.
- The processor clock and some LCD timings were not measured on real hardware.

## Building from source

See [docs/BUILDING.md](docs/BUILDING.md).

## Repository layout

```
src/driver/       MAME driver of the AlphaSmart 3000
src/core/         MAME processor and Flash files changed for this machine
src/frontend/     GTK window, ROM builder and applet test
scripts/          Launchers, build, package and install scripts
tests/            Tests of the ROM builder (they need your own ROM files)
docs/             Installation, build instructions and technical notes
```

The hardware that is emulated is described in
[docs/hardware-map.md](docs/hardware-map.md).

## About

AS3K 1.0. Copyright (C) 2026 Samuel Corona, <https://samuelcorona.ing>.

ROMs and firmware are not included and must be supplied by the user.
AlphaSmart is a trademark of its owner. This project is not affiliated with
or endorsed by them.

## License

AS3K-emu is licensed under the GNU General Public License, version 2 or
later (see [LICENSE](LICENSE)). The files in `src/driver/` and `src/core/`
come from or are made for MAME and keep their `BSD-3-Clause` headers. The
notices of MAME and the libraries it includes are in
[docs/mame-license.txt](docs/mame-license.txt).
