# KKL 409.1 USB K-line cable (clip shell) — product sheet

**Product ID:** `kkl-409-clip` · **SKU:** OBD-KKL409-FT
**Status:** draft · **Units tested:** 0 · **Price:** not set
**Sources:** `product.json`, `SPEC.md`, `README.md`, `catalog.csv`, photos in `photos/`
**Documents:** [`PRODUCTION.md`](PRODUCTION.md) (verbose detail) · [`kkl-409-clip-datasheet.pdf`](kkl-409-clip-datasheet.pdf)

## At a glance

| | |
| --- | --- |
| What it is | USB to OBD-II K-line (KKL 409.1) diagnostic interface |
| USB chip | FTDI FT232R (FT232RL / FT232RQ); genuine not confirmed |
| USB ID | `0403:6001`, REV 0600, first unit serial `AM6KP9MU` |
| USB name | `FT232R USB UART` (FTDI default) |
| Host side | USB-A; appears in Windows as a USB serial (virtual COM) port, first unit COM3 |
| Vehicle side | OBD-II (SAE J1962) 16-pin male |
| Protocols | ISO 9141-2 (K-line), ISO 14230 KWP2000 on K-line, VW KW1281 |
| Cars | VW, Audi, Seat, Skoda with K-line diagnostics, roughly 1996–2005 (some to 2007) |
| Shell | Translucent red, snap-fit, no screws |
| LED | Red |
| Cable | Red translucent USB cable; length not measured |
| Price reference | Similar KKL 409.1 cables list about $13–27 on Newegg (Nov 2026) |

## Identity (first unit, 2026-11-27)

| Item | Value |
| --- | --- |
| USB chip | FTDI FT232R (FT232RL/RQ) |
| VID:PID / REV | `0403:6001`, REV 0600 |
| Serial | `AM6KP9MU` |
| Windows device | USB Serial Converter + USB Serial Port |
| Assigned port | COM3 |
| Driver | FTDI VCP (Windows built-in / FTDI CDM), status OK |
| Default latency timer | 16 ms (stock FTDI setting) |

Plug-in behaviour: Windows detects the cable and installs the FTDI driver automatically. The first
"Device … was configured" event in Event Viewer shows a blank driver name (`null`) — that is logged
before the driver attaches and is normal. The device then appears as "USB Serial Port (COMx)" with
status OK.

The identification above is a bench check of the USB identity. **No unit report is filed in `units/`,
no K-line echo test has been run, and no price has been set** — so the product stays `draft` and
`units_tested = 0`.

## How it works

The cable is a passthrough: the FTDI chip turns USB into a serial port, and the cable's K-line
driver puts that serial data on OBD pin 7. All protocol work is done by the diagnostic software on
the PC. It is a "dumb" KKL interface — it does not answer ELM327 `AT` commands.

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
- ELM327 apps (Torque, Car Scanner, OBD Auto Doctor and similar). A test sending `ATZ` and `ATI`
  at 38400 baud on COM3 returned no reply, which is expected for this cable.

## Setup

1. Plug the cable into a USB port and wait for Windows to install the FTDI driver.
2. Device Manager > Ports (COM & LPT): note the COM number (for example COM3).
3. Port Properties > Port Settings > Advanced: set **Latency Timer to 1 ms**. Leave the rest at
   default; K-line timing is tight and 16 ms can cause dropouts.
4. Keep the port in the range **COM1–COM4** — older VAG software only scans those ports.
5. Plug the OBD end into the car and turn the **ignition ON** (engine off is fine).
6. In the software (for example VCDS-Lite), select the COM port, run its port test, then connect to
   a module.

## Troubleshooting

| Symptom | Cause / fix |
| --- | --- |
| App says "no response" or can't read the adapter | It is an ELM327 app. Use K-line software such as VCDS-Lite. |
| Port opens but no modules respond | Ignition off, or the car uses CAN diagnostics (most cars from 2006 onward). |
| Intermittent dropouts | Set Latency Timer to 1 ms; close other apps holding the COM port. |
| Software can't find the port | Move the port to COM1–COM4 in Advanced settings. |
| Blank driver event in Event Viewer | Normal first event before the driver attaches; check Device Manager. |

## Test per unit (before it ships)

1. Run `Identify-Cable.bat`, pick this cable, tag the unit (A1, A2 …).
2. Echo test with 12 V on OBD pin 16 (car with ignition off, or a 12 V supply): result must be `pass`.
3. Report lands in `units/`; one line is added to `units-log.csv` in the master folder.

## Photos

- `photos/kkl-409-clip_label-closeup_11667.jpg`
- `photos/kkl-409-clip_label-wood_11763.jpg`
- `photos/kkl-409-clip_full_11666.jpg`
- `photos/kkl-409-clip_full_11670.jpg`
- `photos/kkl-409-clip_full_11671.jpg`
- `photos/kkl-409-clip_full_11695.jpg`
- `photos/kkl-409-clip_connector-front_11760_ASSUMED.jpg` — taken on the same table; confirm it
  shows this model before publishing.

## Listing draft

**Title:** KKL 409.1 USB K-Line OBD2 Diagnostic Cable for VW, Audi, Seat, Skoda (about 1996–2005)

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

- Cable length (measure).
- Confirm the LED behaviour: normally lights; was off while Windows had no driver loaded. Does it
  need the USB driver, or 12 V on pin 16?
- Confirm the pinout by looking into the OBD plug.
- Confirm whether the FT232R is genuine.
- Set a price and file at least one passing unit report.
