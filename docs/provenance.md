# ROM provenance

These files are not distributed with this repository; they must be supplied
by the user from their own AlphaSmart 3000 hardware.

| Machine (MAME shortname) | Description | Image file | SHA-256 |
|---|---|---|---|
| `asma3ksb` | System 3 minimal boot Flash | `os3k_min_boot.bin` | `2829f10fd52537524291d3fbf1f0dd3346c336c282373ab97eb88879983e251c` |
| `asma3ksw` | System 3 with AlphaWord Plus Flash | `os3k_min_writer.bin` | `1d5002e2e54c732768ee1e296eb9ca868d06935e07afb0d0d9e01e9b5d7135bb` |

Both images are 1,048,576 bytes (1 MiB), matching the AS3000's Flash size.

The LCD controller (HD44780-family) also needs its character-generator ROM,
packaged as `ks0066.zip`, the same KS0066 font ROM family used by the other
AlphaSmart-line emulators in this series.

Diagnostic machine configurations (`asma3kdi`, `asma3kdv`, `asma3kdvl`) in the
driver are MAME-level startup-diagnostic variants of the same hardware model,
used during development to validate boot behavior with an invalid or valid
applet present; they are not a separate tool and do not require different ROM
material.
