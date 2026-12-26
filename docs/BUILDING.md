# Building

AS3K's MAME driver (`src/driver/alphasma3k.cpp`, machine name `alphasma3k` /
`alphasma3k_diag`) builds against MAME 0.289 sources. Build it as a MAME
skeleton driver the same way other skeleton drivers in that tree are built,
then point the front-end scripts in `scripts/` at the resulting `alphasma3k`
binary via the `AS3K_ROMPATH` environment variable and the frontend's
`--rom`/`--rompath` options (see `src/frontend/backend.py`).

The front end requires GTK3 (PyGObject: `Gtk`, `Gdk`, `GdkPixbuf`, `GLib`)
and Python 3.

ROM files are not provided. The driver expects a System 3 Flash image (see
`docs/provenance.md`) and the KS0066-family character-generator ROM used by
the HD44780 LCD controller.
