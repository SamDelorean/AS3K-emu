# Provenance and reuse

## ROM files

They are not distributed with this repository. You must supply them from your
own AlphaSmart 3000.

| Machine    | File                  | Size          | SHA-1 |
| ---------- | --------------------- | ------------- | ----- |
| `asma3ksw` | `os3k_min_writer.bin` | 1048576 bytes | `02ae5d564b48476abf7067b71a7e0166e471bdfa` |
| `asma3ksb` | `os3k_min_boot.bin`   | 1048576 bytes | `c2936532f37514d0eaa74e2cf97bf96bb17e883d` |
| LCD        | `ks0066_f05.bin`      | 4096 bytes    | `0196e871584ee5d370856e7307c0f9d1466e3e51` |

| File                  | SHA-256 |
| --------------------- | ------- |
| `os3k_min_writer.bin` | `1d5002e2e54c732768ee1e296eb9ca868d06935e07afb0d0d9e01e9b5d7135bb` |
| `os3k_min_boot.bin`   | `2829f10fd52537524291d3fbf1f0dd3346c336c282373ab97eb88879983e251c` |

`asma3ksw` is System 3 with AlphaWord Plus and is the one the window uses.
`asma3ksb` is System 3 without SmartApplets and is optional. MAME reports
`ks0066_f05.bin` as "needs redump"; the emulator works with it.

The driver also lists `asma3k`, the dump of a physical Flash chip, which does
not boot yet, and `asma3kdi`, `asma3kdv` and `asma3kdvl`, which are startup
tests used during development.

## Code from MAME

AS3K is built from the official MAME 0.289 source, commit
`f34f02505e32c1993c6a782b6814232cbfc74e36`. These files replace or extend it:

| File | Change |
| ---- | ------ |
| `src/driver/alphasma3k.cpp`, `as3k_usbip.inc` | The AlphaSmart 3000 machine |
| `src/core/mc68328.*`                          | Serial port, bootstrap mode, infrared and open-drain port E of the MC68EZ328 |
| `src/core/mc68ez328_bootstrap.*`              | Own implementation of the documented bootstrap services; it is not the Motorola ROM |
| `src/core/intelfsh.*`                         | Intel 28F008B3 Flash |
