# OBD Store - product catalogue

4 products in the catalogue. 4 are drafts, 0 units have been tested in total.

## The catalogue as it stands

`catalog.csv` lists 4 products, all draft, none with a unit tested or a price:

- `kkl-409-clip` and `kkl-409-screw`: K-line KKL 409.1, FT232R, `0403:6001`
- `galletto-1260` — EOBD2 Galletto 1260 USB ECU flasher cable: FTDI FT232R, `0403:6001` — K-line (OBD pin 7) ECU flash read / write
- `vag-can-pro` — VCP VAG CAN PRO V5.5.1 USB diagnostic cable: FTDI FT245R (USB FIFO) + protocol microcontroller, `0403:6001` — CAN TP2.0; UDS (ISO 14229); KWP2000; K-line (ISO 9141)

## Every product

| Product | Name | Chip | USB ID | Units tested | Price | Status | Sheet |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `kkl-409-clip` | KKL 409.1 USB K-line cable (clip shell) | FTDI FT232R | `0403:6001` | 0 | not set | draft | `kkl-409-clip/SHEET.md` |
| `kkl-409-screw` | KKL 409.1 USB K-line cable (screw shell, LED) | FTDI FT232R (stated for the model; confirm on a unit) | `0403:6001 (stated; confirm)` | 0 | not set | draft | `kkl-409-screw/SHEET.md` |
| `galletto-1260` | EOBD2 Galletto 1260 USB ECU flasher cable | FTDI FT232R | `0403:6001` | 0 | not set | draft | `galletto-1260/SHEET.md` |
| `vag-can-pro` | VCP VAG CAN PRO V5.5.1 USB diagnostic cable | FTDI FT245R (USB FIFO) + protocol microcontroller | `0403:6001` | 0 | not set | draft | `vag-can-pro/SHEET.md` |

## What "draft" means here

A draft is a real cable with a known identity, not a promise. The USB chip, USB ID and first-unit
serial are recorded in `catalog.csv`. What is still missing is a filed unit report: the K-line echo
test (or a car test for the CAN/UDS interface) has not been run and passed, so the catalogue shows
`units_tested = 0` and no price.

A product becomes **ready** only when its folder holds a passing report in `units/`, its photos and
measured cable length are in, and a price is confirmed. Nothing is published before that.

*Diagnostics and ECU work change how a car behaves. Keep battery voltage stable (use a charger for long sessions) and save original values or files before changing anything.*
