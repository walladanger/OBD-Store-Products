# KKL 409.1 USB K-line cable (screw shell, LED) — product sheet

**Product ID:** `kkl-409-screw` · **SKU:** OBD-KKL409-LED
**Status:** draft · **Units tested:** 0 · **Price:** not set
**Sources:** `product.json`, `SPEC.md`, `catalog.csv`
**Documents:** [`PRODUCTION.md`](PRODUCTION.md) (verbose detail) · [`kkl-409-screw-datasheet.pdf`](kkl-409-screw-datasheet.pdf), photos in `photos/`

## At a glance

| | |
| --- | --- |
| What it is | USB to OBD-II K-line (KKL 409.1) diagnostic interface |
| USB chip | FTDI FT232R — stated for the model, **not yet confirmed on a unit** |
| USB ID | `0403:6001` — stated, **confirm with `Identify-Cable.bat`** |
| Host side | USB-A; appears in Windows as a USB serial (virtual COM) port |
| Vehicle side | OBD-II (SAE J1962) 16-pin male |
| Protocols | ISO 9141-2 (K-line), ISO 14230 KWP2000 on K-line, VW KW1281 |
| Cars | VW, Audi, Seat, Skoda with K-line diagnostics, roughly 1996–2005 (some to 2007) |
| Shell | Translucent red, 4 Phillips screws |
| LED | Small red LED under the label |
| Cable | Red translucent USB cable; length not measured |
| Price reference | Similar KKL 409.1 cables list about $13–27 on Newegg (Nov 2026) |

No unit report is filed in `units/`, no echo test has been run, and no price has been set — so the
product stays `draft` and `units_tested = 0`. The chip and USB ID above are the stated model spec;
the first `Identify-Cable.bat` run on a unit confirms or corrects them.

## Identity

| Item | Value |
| --- | --- |
| Label on the shell | VAG KKL |
| Shell | Translucent red, 4 Phillips screws |
| LED | Yes, small red LED under the label |
| Cable | Red translucent USB cable; length: measure |
| Vehicle plug | OBD-II (SAE J1962) 16-pin male |
| PC plug | USB-A; appears as a USB serial (COM) port |
| USB chip | FTDI FT232R (stated; confirm) |
| VID:PID / REV | `0403:6001` (stated; confirm) |
| USB product string | From the first report |

The screw shell is an advantage for identification: the board is visible without breaking anything,
so the chip can be read directly before trusting the USB ID.

## How it works

A KKL 409.1-style passthrough: a USB-serial chip plus a K-line driver on OBD pin 7. Diagnostic
software on the PC does all the protocol work.

## OBD pins

Expected pinout (to be confirmed by looking into the plug):

| Pin | Use |
| --- | --- |
| 4 | Chassis ground |
| 5 | Signal ground |
| 7 | K-line |
| 15 | L-line |
| 16 | +12 V battery (powers the K-line driver) |

## Compatibility

**Works with**

- VW, Audi, Seat and Skoda with K-line diagnostics, roughly 1996–2005 (some models to 2007).
- Other K-line OBD-II cars of that era (ISO 9141-2 / ISO 14230 KWP2000) with K-line software.
- Software that drives a plain COM-port KKL interface: VCDS-Lite, VAG-COM 311 / 409.1-era
  releases, VAG KKL tools and other K-line utilities.

**Does not work with**

- CAN-bus diagnostics (ISO 15765): most VW/Audi from about 2005, every US-market car from 2008.
- SAE J1850 PWM / VPW (older Ford / GM).
- UDS over CAN.
- ELM327 apps (Torque, Car Scanner, OBD Auto Doctor and similar).

## Setup

1. Plug the cable into the PC and let Windows install the USB-serial driver.
2. Device Manager > Ports: note the COM number.
3. If the chip is FTDI, set the **latency timer to 1 ms** and keep the port in **COM1–COM4** for
   older VAG software.
4. Select that COM port in the diagnostic software.
5. Plug the cable into the car's OBD-II port and switch the **ignition ON** (engine off is fine).

## Test per unit (before it ships)

1. Run `Identify-Cable.bat`, pick this cable, tag the unit (A1, A2 …).
2. Echo test with 12 V on OBD pin 16 (car with ignition off, or a 12 V supply): result must be `pass`.
3. Report lands in `units/`; one line is added to `units-log.csv` in the master folder.

## Photos

- `photos/kkl-409-screw_label-led-closeup_11668.jpg`
- `photos/kkl-409-screw_full_11665.jpg`
- `photos/kkl-409-screw_full_11696.jpg`

## Listing draft

**Title:** KKL 409.1 USB K-Line OBD2 Diagnostic Cable for VW, Audi, Seat, Skoda (about 1996–2005) —
screw shell with LED

- USB to OBD-II K-line interface (KKL 409.1 type) for older VW-group cars
- Talks ISO 9141-2, KWP2000 on K-line and VW KW1281
- Shows up in Windows as a COM port; works with K-line diagnostic software such as VCDS-Lite
- Does NOT work on CAN cars: most VW/Audi from 2005 and every US car from 2008
- Each cable tested before shipping (USB ID and K-line echo)

**Price:** not set — similar KKL 409.1 cables list for about $13–27 on Newegg (Nov 2026).

## Before selling (check, not legal advice)

- Keep "VAG-COM", "VCDS" and "Ross-Tech" out of the title and the photos' main text: they are
  Ross-Tech product names. "Works with VCDS-Lite" is a compatibility statement — confirm it first.
- The CE mark on the shell is the factory's claim; you are the seller of record for what you list.
- List only what a unit actually passed in its test report.

## Open questions

- Confirm the USB chip and VID:PID on a unit (stated FT232R / `0403:6001`, unconfirmed).
- Cable length (measure).
- Confirm the pinout by looking into the OBD plug.
- Set a price and file at least one passing unit report.
