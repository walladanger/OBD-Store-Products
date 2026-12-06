# KKL 409.1 USB K-line cable (clip shell)

Full product sheet: [`SHEET.md`](SHEET.md)

Status: **draft** — chip, cable length, pinout and price are filled in after `Identify-Cable.bat` reports and a bench check.

## Identity

| Item | Value |
| --- | --- |
| Product ID | `kkl-409-clip` |
| Label on the shell | KKL VAG-COM for 409.1 / CE |
| Shell | translucent red, snap-fit (no screws seen) |
| LED | red; normally lights, was off while the driver was missing; confirm whether it needs the USB driver or 12 V on pin 16 |
| Cable | red translucent USB cable; length: _measure_ |
| Vehicle plug | OBD-II (SAE J1962) 16-pin male |
| PC plug | USB-A; appears as a USB serial (COM) port |
| USB chip | FTDI FT232R (FT232RL/RQ), from the first unit; genuine not confirmed |
| VID:PID / REV | 0403:6001, REV 0600 (unit serial AM6KP9MU) |
| USB product string | FT232R USB UART (FTDI default; confirm in the report) |

## What it does

- Protocols: ISO 9141-2 (K-line), ISO 14230 KWP2000 on K-line, VW KW1281.
- Cars: VW, Audi, Seat, Skoda with K-line diagnostics, roughly 1996–2005, plus other K-line OBD-II cars of that era with suitable software.
- Not supported: CAN (most VW/Audi from 2005, every US car from 2008), J1850 PWM/VPW, UDS over CAN.

## Expected OBD pins (verify by looking into the plug)

| Pin | Use |
| --- | --- |
| 4 | Chassis ground |
| 5 | Signal ground |
| 7 | K-line |
| 15 | L-line |
| 16 | +12 V battery (powers the K-line driver) |

## Software

| Software | Status |
| --- | --- |
| VCDS-Lite (Ross-Tech) | made for third-party K-line cables; test with this cable before listing |
| Generic KKL / K-line software | plain COM-port use |
| Tools needing the FTDI D2XX driver | only if the chip report says FTDI |

## Test per unit (before it ships)

1. Run `Identify-Cable.bat`, pick this cable, tag the unit (A1, A2 …).
2. Echo test with 12 V on pin 16 (car with ignition off, or a 12 V supply): result must be `pass`.
3. Report lands in `units/`; one line is added to `units-log.csv` in the master folder.

## Photos

- `photos/kkl-409-clip_connector-front_11760_ASSUMED.jpg`
- `photos/kkl-409-clip_full_11666.jpg`
- `photos/kkl-409-clip_label-closeup_11667.jpg`
- `photos/kkl-409-clip_full_11670.jpg`
- `photos/kkl-409-clip_full_11671.jpg`
- `photos/kkl-409-clip_full_11695.jpg`
- `photos/kkl-409-clip_label-wood_11763.jpg`

kkl-409-clip_connector-front_11760_ASSUMED.jpg was taken on the same table as this cable; confirm it shows this model.

## Listing draft

**Title:** KKL 409.1 USB K-Line OBD2 Diagnostic Cable for VW, Audi, Seat, Skoda (about 1996-2005)

- USB to OBD-II K-line interface (KKL 409.1 type) for older VW-group cars
- Talks ISO 9141-2, KWP2000 on K-line and VW KW1281
- Shows up in Windows as a COM port; works with K-line diagnostic software such as VCDS-Lite
- Does NOT work on CAN cars: most VW/Audi from 2005 and every US car from 2008
- Each cable tested before shipping (USB ID and K-line echo)

**Price:** _set later_ — similar KKL 409.1 cables list for about $13–27 on Newegg (Nov 2026).

## Before selling (check, not legal advice)

- Keep "VAG-COM", "VCDS" and "Ross-Tech" out of the title and photos' main text: they are Ross-Tech product names. Saying "works with VCDS-Lite" is a compatibility statement; confirm it first.
- The CE mark on the shell is the factory's claim; you are the seller of record for what you list.
- List only what a unit passed in its test report.
