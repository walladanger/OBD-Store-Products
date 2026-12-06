# VCP VAG CAN PRO V5.5.1 USB Diagnostic Cable (FTDI FT245R)

Full product sheet: [`SHEET.md`](SHEET.md)

## Overview
The VAG CAN PRO (VCP) is a USB-to-OBD-II diagnostic interface for Volkswagen, Audi, Seat and Skoda vehicles. It supports **CAN bus, UDS and K-line**, so it covers both older K-line cars and newer CAN-based VAG models. It is used with the VCP software (`vagcanpro.exe`) to read and clear fault codes, view live data, and do coding and adaptations.

## Tested hardware details (verified on Windows 11, 2026-11-27)
| Item | Value |
|---|---|
| USB chip | FTDI FT245R (USB to parallel FIFO) |
| USB IDs | VID 0403, PID 6001 |
| USB device name (EEPROM) | FT245R USB FIFO |
| Serial number | A90QMD53 |
| Windows device | USB Serial Converter + USB Serial Port |
| Assigned port | COM5 |
| Driver | FTDI (installed automatically), status OK |

Unlike FT232R-based KKL cables, the FT245R talks to an on-board microcontroller that handles the CAN, UDS and K-line protocols. It does **not** answer ELM327 "AT" commands.

## Features
- Fault codes: read and clear in all supported control modules.
- Live data / measuring blocks.
- Coding (long coding and short coding) and adaptations.
- Basic settings and output tests (depending on module).
- Protocols: CAN TP2.0, UDS (ISO 14229), KWP2000 and K-line (ISO 9141).

## Compatibility
**Works with:**
- VW, Audi, Seat and Skoda, from older K-line models through CAN and UDS models (roughly 1996 to the mid 2010s).
- Example: 2014 VW CC (CAN-based diagnostics).

**Limitations:**
- VAG group vehicles only. It is not a generic multi-brand scanner.
- Not compatible with ELM327 apps, VCDS or ODIS.
- Newest MQB / MLB-Evo models and gateway-protected cars may have limited coverage. Check the software's vehicle list.
- Some kits need a USB licence dongle plugged in while the software runs.

## Setup
1. Install the VCP software from the supplied CD or download (for example to `C:\vcp6`).
2. Plug in the cable. If Device Manager shows "FT245R USB FIFO" with a yellow mark, update the driver from the VCP driver folder (for example `C:\vcp6\Driver VCP`). Repeat for "USB Serial Converter" if it appears separately.
3. Confirm it appears under Ports as "USB Serial Port (COMx)".
4. Plug in the licence dongle, if your kit includes one.
5. Connect the cable to the car's OBD port and turn the **ignition ON** (engine off).
6. Run `vagcanpro.exe` as administrator. Let it detect the interface, then select a control module.
7. **Before changing any coding, save the original coding.**

## Troubleshooting
| Symptom | Cause / fix |
|---|---|
| Software can't find the interface | Install the VCP driver from the software folder. Try another USB port. Run as administrator. |
| Software runs in demo mode or won't start | Licence dongle missing or not detected. |
| No response from modules | Ignition off, wrong protocol selected, or module not supported. |
| ELM327 app can't read the cable | Expected. Use the VCP software. |

## Safety
Coding and adaptations change how the car's modules behave. Keep the battery voltage stable (use a charger for long sessions) and save original values before making changes.

## In the box
- 1 x VCP VAG CAN PRO V5.5.1 USB to OBD-II 16-pin cable (FTDI FT245R)
- Software CD (VCP software and drivers)
- USB licence dongle (on some variants)
