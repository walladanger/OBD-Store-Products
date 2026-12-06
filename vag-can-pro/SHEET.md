# VCP VAG CAN PRO V5.5.1 USB diagnostic cable — product sheet

**Product ID:** `vag-can-pro` · **SKU:** OBD-VCP551-245
**Status:** draft · **Units tested:** 0 · **Price:** not set
**Sources:** `product.json`, `README.md`, `catalog.csv`
**Documents:** [`PRODUCTION.md`](PRODUCTION.md) (verbose detail) · [`vag-can-pro-datasheet.pdf`](vag-can-pro-datasheet.pdf)

## At a glance

| | |
| --- | --- |
| What it is | USB diagnostic interface for VW, Audi, Seat and Skoda: CAN, UDS and K-line |
| USB chip | FTDI FT245R (USB FIFO) + on-board protocol microcontroller |
| USB ID | `0403:6001`, USB name `FT245R USB FIFO`, first unit serial `A90QMD53` |
| Host side | USB-A; USB serial port, first unit COM5 |
| Vehicle side | OBD-II (SAE J1962) 16-pin male |
| Protocols | CAN TP2.0, UDS (ISO 14229), KWP2000, K-line (ISO 9141) |
| Coverage | VW-group K-line through CAN/UDS models, roughly 1996 to the mid 2010s |
| Software | VAG CAN PRO 5.5.1 (`vagcanpro.exe`); USB licence dongle on some kits |
| Photos | None in `photos/` yet |
| Price reference | Not set |

No unit report is filed in `units/`, no protocol test has been run on a car, and no price has been
set — the product stays `draft` and `units_tested = 0`.

## Identity (first unit, 2026-11-27)

| Item | Value |
| --- | --- |
| USB chip | FTDI FT245R (USB to parallel FIFO) |
| VID:PID | `0403:6001` |
| USB device name (EEPROM) | `FT245R USB FIFO` |
| Serial | `A90QMD53` |
| Windows device | USB Serial Converter + USB Serial Port |
| Assigned port | COM5 |
| Driver | FTDI (installed automatically), status OK |

Unlike FT232R-based KKL cables, the FT245R talks to an on-board microcontroller that handles the
CAN, UDS and K-line protocols. It does **not** answer ELM327 `AT` commands.

## Features

- Fault codes: read and clear in all supported control modules.
- Live data / measuring blocks.
- Coding (long coding and short coding) and adaptations.
- Basic settings and output tests (depending on module).
- Protocols: CAN TP2.0, UDS (ISO 14229), KWP2000 and K-line (ISO 9141).

## Compatibility

**Works with**

- VW, Audi, Seat and Skoda, from older K-line models through CAN and UDS models (roughly 1996 to
  the mid 2010s).
- Example: 2014 VW CC (CAN-based diagnostics).

**Limitations**

- VAG-group vehicles only. It is not a generic multi-brand scanner.
- Not compatible with ELM327 apps, VCDS or ODIS.
- Newest MQB / MLB-Evo models and gateway-protected cars may have limited coverage. Check the
  software's vehicle list.
- Some kits need a USB licence dongle plugged in while the software runs.

## Setup

1. Install the VCP software from the supplied CD or a download (for example to `C:\vcp6`).
2. Plug in the cable. If Device Manager shows "FT245R USB FIFO" with a yellow mark, update the
   driver from the VCP driver folder (for example `C:\vcp6\Driver VCP`). Repeat for "USB Serial
   Converter" if it appears separately.
3. Confirm it appears under Ports as "USB Serial Port (COMx)".
4. Plug in the licence dongle, if the kit includes one.
5. Connect the cable to the car's OBD port and turn the **ignition ON** (engine off).
6. Run `vagcanpro.exe` as administrator, let it detect the interface, then select a control module.
7. **Before changing any coding, save the original coding.**

## Troubleshooting

| Symptom | Cause / fix |
| --- | --- |
| Software can't find the interface | Install the VCP driver from the software folder. Try another USB port. Run as administrator. |
| Software runs in demo mode or won't start | Licence dongle missing or not detected. |
| No response from modules | Ignition off, wrong protocol selected, or module not supported. |
| ELM327 app can't read the cable | Expected. Use the VCP software. |

## Safety

Coding and adaptations change how the car's modules behave. Keep the battery voltage stable (use a
charger for long sessions) and save original values before making changes.

## In the box

- 1 x VCP VAG CAN PRO V5.5.1 USB to OBD-II 16-pin cable (FTDI FT245R)
- Software CD (VCP software and drivers)
- USB licence dongle (on some variants)

## Listing considerations

- VCP software is a paid, licensed product from its original developer; clone kits often ship
  unlicensed copies and dongles. Confirm what you may legally ship before including software or a
  dongle.
- Be precise about what the unit reaches. Test each unit with its software on a car before listing
  modules or model years.
- List only what a unit actually passed in its test report.

## Photos

None yet. `photos/` contains only `.gitkeep`. Needed: cable, OBD plug, label, and the board /
chip if the shell opens.

## Test per unit (before it ships)

1. Run `Identify-Cable.bat`, pick this cable, tag the unit.
2. USB identity report: FT245R, VID:PID, serial; confirm the software detects the interface.
3. Read fault codes from at least one module on a known car, and save the original coding before
   any change.
4. Record which modules and model years the unit actually reached in its report.

## Open questions

- Photos and measured cable length.
- Whether the kit includes a licence dongle and licensed software.
- Power draw / whether the interface needs 12 V on pin 16 (not recorded).
- Confirm at least one car test, then set a price.
