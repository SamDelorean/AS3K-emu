# AlphaSmart 3000 hardware map

What the emulator models. The main parts were identified on the original
board; addresses and signals were checked by running the original System 3
firmware.

| Part       | Model |
| ---------- | ----- |
| CPU        | Motorola MC68EZ328 (DragonBall EZ), run at 16 MHz; the clock was not measured |
| RAM        | HY62U8200, 256 KiB, battery-backed |
| Flash      | Intel 28F008B3, 1 MiB |
| LCD        | 40x4 characters, two KS0066-compatible controllers, rendered as 240x36 pixels |
| USB        | Philips PDIUSBD11D |
| Serial     | SP3223 RS-232 transceiver |
| Keyboard   | 15 columns by 8 rows; 74HC574 latch for eight of the columns |

## Memory

| Address                     | Contents |
| --------------------------- | -------- |
| `0x00000000` - `0x0003FFFF` | RAM |
| `0x00400000` - `0x004FFFFF` | Flash |
| `0x00600000`                | Keyboard column latch (write only) |

Within the Flash, SmartApplets are stored from `0x00408000` up to
`0x004BFFFF` and System 3 starts at `0x004C0000`.

## LCD (port C)

| Pin | Signal |
| --- | ------ |
| PC0 - PC3 | DB4 - DB7, 4-bit data |
| PC4 | R/W |
| PC5 | RS |
| PC6 | Enable of the controller for the upper two rows |
| PC7 | Enable of the controller for the lower two rows |

## Keyboard

Columns are active low. Port A bits 0 to 6 drive seven columns and the latch
drives the other eight. Rows are read on port D, also active low.

## Other signals

| Pin | Use |
| --- | --- |
| PB3 - PB6 | PC keyboard connection (PS/2) |
| PE0 - PE2 | USB chip: suspend, SDA and SCL of its I2C bus |
| PE4, PE5  | Serial receive and transmit |
| PF1, PF2  | USB chip: interrupt and reset |
| PG2 | Power of the RS-232 transceiver |
| PG4 | High when the batteries are good |
| PG5 | Low during reset selects the serial bootstrap |

## Flash

The model answers as Intel `0x89`, device `0xD3` (bottom boot): eight blocks
of 8 KiB and fifteen of 64 KiB. Programming only changes bits from 1 to 0, as
in the real chip. The exact suffix of the chip on the board, top or bottom
boot, is not confirmed.

## Tested with the original firmware

| Function | State |
| -------- | ----- |
| Start, LCD and keyboard | Works |
| AlphaWord Plus and documents kept after closing | Works |
| Installing and running a SmartApplet in Flash | Works |
| Printing through the serial port | Works |
| Send to PC (PS/2) | Partly verified |
| USB, by USB/IP on Linux | Works for the file transfer tested; off by default |
| Infrared | Not finished |
| Macintosh keyboard connection (ADB) | Does not work yet |
