# EOBD2 Galletto 1260 USB ECU flasher cable — product sheet

**Product ID:** `galletto-1260` · **SKU:** OBD-GAL1260-FT
**Status:** draft · **Units tested:** 0 · **Price:** not set
**Sources:** `product.json`, `README.md`, `catalog.csv`
**Documents:** [`PRODUCTION.md`](PRODUCTION.md) (verbose detail) · [`galletto-1260-datasheet.pdf`](galletto-1260-datasheet.pdf)

## At a glance

| | |
| --- | --- |
| What it is | USB to OBD-II K-line **ECU flash read/write** cable (chip tuning interface) |
| USB chip | FTDI FT232R |
| USB ID | `0403:6001`, USB name `EOBD2`, first unit serial `47514789` |
| Host side | USB-A; USB serial (virtual COM) port, first unit COM4 |
| Vehicle side | OBD-II (SAE J1962) 16-pin male |
| Protocol | K-line on OBD pin 7 — ECU flash read/write |
| ECUs | Bosch, Siemens, Marelli, Delphi families listed below |
| Typical cars | VW-group 1.9 TDI PD / 1.8T, BMW E36–E53, PSA HDi, Fiat/Alfa JTD, roughly 1998–2007 |
| Software | EOBD2-type ECU flasher ("New Serial") — licensing to confirm |
| Photos | None in `photos/` yet |
| Price reference | Not set |

No unit report is filed in `units/`, no read/write test has been run, and no price has been set —
the product stays `draft` and `units_tested = 0`.

## Identity (first unit, 2026-11-27)

| Item | Value |
| --- | --- |
| USB chip | FTDI FT232R |
| VID:PID | `0403:6001` |
| USB device name (EEPROM) | `EOBD2` |
| Serial | `47514789` |
| Windows device | USB Serial Converter + USB Serial Port |
| Assigned port | COM4 |
| Driver | FTDI 2.12.36.20 (installed by Windows Update), status OK |
| ELM327 test | No reply to `ATZ` / `ATI` at 9600, 10400, 38400 and 115200 baud (expected) |

The `EOBD2` USB name is what the Galletto software looks for to recognise the cable.

## What it does

- Reads and writes ECU flash memory (for example 29F400 / 29F800 chips) over K-line, OBD pin 7.
- Some ECUs need **Boot mode** — a pin on the ECU board bridged to ground, done on the bench.
- No checksum correction, no immobilizer (EEPROM) reading, no fault codes, no live data.
- It is **not a scan tool**: no fault codes, live data, coding or adaptations.

## Supported ECU families (from the published Galletto 1260 list)

| Maker | Families |
| --- | --- |
| Bosch | EDC15 (C2, C3, C4, C5, C6, C7, P, VM); EDC16 (C8, C9, C31, C34, C39, U1, U31) — older software versions only; ME7.1, ME7.1.1, ME7.5, ME7.2.x, ME7.3.x (Boot mode); M2.1, M5.2, ME2.1, ME744 / ME745 |
| Siemens | MS41 / MS42 / MS43; MSS50 / 52 / 53 / 54; SID 801 / 804 / 806 / 881; Sirius 32 / 34 |
| Marelli | IAW 48P2, 49F, 4AF, 59F, 5NF |
| Delphi | DDCR |

Typical vehicles: VW / Audi / Seat / Skoda 1.9 TDI PD and 1.8T (roughly 1998 to 2007), BMW
E36 / E46 / E39 / E53, PSA HDi, Fiat / Alfa JTD and similar.

## Does NOT work with

- **CAN-only, protected ECUs** such as Bosch MED17 / EDC17 and Simos 8+. That includes the
  2014 VW CC and most cars from about 2008 onward.
- ELM327 apps (Torque, OBD Auto Doctor and similar).
- General diagnostics (fault codes, coding, adaptations). Use VCDS, OBDeleven or a scan tool.

## Setup

1. Plug in the cable and let Windows install the FTDI driver.
2. Device Manager: check the port (for example COM4). Keep it **below COM10**; change it under
   Port Settings > Advanced if needed.
3. If the software won't detect the cable, roll the driver back to the older FTDI driver supplied
   with the cable (the "FTDI FT8U2XX Device" driver) and stop Windows from updating it.
4. Install and run the "New Serial" / ECU Flasher software, then select the ECU type.
5. Connect a **battery charger or stable power supply** to the car, then turn the ignition on.
6. **Always read and save the original file before writing anything.**

## Troubleshooting

| Symptom | Cause / fix |
| --- | --- |
| Software says the interface isn't found | Driver mismatch. Roll back to the cable's original FTDI driver. Check the port is below COM10. |
| No communication with the ECU | ECU not supported, ignition off, or Boot mode needed. |
| Read finishes with a checksum error, or the file is full of 0xFF | Counterfeit FTDI chip dropping bytes, or unstable voltage. Use a charger and a short USB cable, retry. |
| Car won't start after a write | Restore the original file. Galletto doesn't correct checksums, so the file must already be checksum-correct. |

## Safety

ECU flashing can disable a vehicle if interrupted or if a wrong file is written. Keep the battery
voltage stable, don't let the PC sleep, and keep a backup of the original read.

## In the box

- 1 x EOBD2 Galletto 1260 USB to OBD-II 16-pin cable (FTDI FT232R)
- Software CD (New Serial / ECU Flasher), **if** included by the seller

## Listing considerations

- The interface is a clone of FG Technology's EOBD2 interface. Keep FG Technology names and logos
  out of the listing.
- The "New Serial" / ECU Flasher software bundled with clones is commonly an unlicensed copy:
  confirm what you may legally ship before including any software or CD.
- US: the EPA has pursued Clean Air Act cases against sellers of tuning products that defeat
  emissions controls. Keep the listing to **reading and backing up ECU data**, with no delete or
  defeat claims. Not legal advice.
- List only what a unit actually passed in its test report.

## Photos

None yet. `photos/` contains only `.gitkeep`. Needed: cable, OBD plug, label, and a photo of the
board / chip if the shell opens.

## Test per unit (before it ships)

1. Run `Identify-Cable.bat`, pick this cable, tag the unit.
2. USB identity report: chip, VID:PID, USB name `EOBD2`, serial.
3. Bench read of a supported ECU (with a stable 12 V supply): the read must complete and the dump
   must have a sane checksum, not a page of `0xFF`.
4. Never write to a customer car as a test. Write only to a known-good bench ECU and restore it.

## Open questions

- Photos and measured cable length.
- Which software (and which licence) ships with the kit.
- Confirm at least one supported ECU read on the bench, then set a price.
