# Galletto 1260 (EOBD2) USB ECU Read/Write Cable, FTDI FT232R - production detail sheet

**Product ID:** `galletto-1260` · **SKU:** OBD-GAL1260-FT · **Status:** draft · **Units tested:** 0 · **Price:** not set

**Short sheet:** [`SHEET.md`](SHEET.md) · **Datasheet:** [`galletto-1260-datasheet.pdf`](galletto-1260-datasheet.pdf) · **Store slug:** `galletto-1260-eobd2-ecu-read-write-cable`

> A K-line ECU flash cable for the pre-CAN tuning era - not a scan tool.

## At a glance

| | |
| --- | --- |
| Role | USB to OBD-II K-line ECU flash read/write interface (EOBD2 / Galletto 1260 type) |
| USB chip | FTDI FT232R with the USB name "EOBD2" |
| USB ID | 0403:6001, serial 47514789, COM4 |
| Vehicle side | OBD-II / SAE J1962 16-pin male |
| Protocol | K-line on OBD pin 7; some ECUs need Boot mode on the bench |
| ECUs | Bosch EDC15/EDC16/ME7/M2.1/M5.2, Siemens MS4x/MSS5x/SID, Marelli IAW, Delphi DDCR |
| Software | EOBD2-type "New Serial" flasher - licensing/source to confirm |
| Status | Draft - identity checked, no read/write test, no price |

## Identity and provenance

| Field | Value |
| --- | --- |
| Product ID | galletto-1260 |
| SKU | OBD-GAL1260-FT |
| Folder | galletto-1260/ |
| Shell / cable | Moulded OBD plug, USB-A tail; exact shell colour not recorded |
| USB descriptor | EOBD2, VID:PID 0403:6001 |
| First-unit serial | 47514789 |
| First-unit COM port | COM4 (Windows 11) |
| Driver seen | FTDI 2.12.36.20 installed by Windows Update, status OK |
| ELM327 probe | No reply at 9600 / 10400 / 38400 / 115200 - expected |
| Measured length | Not measured; listings of this model often state about 1.25 m |
| Units on hand | Not recorded |

## Hardware notes

- The FT232R is configured with the USB product string "EOBD2", which is how EOBD2-type flashing software recognises the cable. The string lives in the FT232R's 1024-bit EEPROM.
- Data path: USB -> FT232R UART -> K-line transceiver -> OBD pin 7 -> ECU diagnostic line. The cable is a bridge; the flashing protocol and checksum handling live in the PC software.
- The 1260 is a K-line tool. ECUs that need CAN, or that are protected (Bosch MED17/EDC17, Simos 8+) are out of scope.
- Some ECUs can be read/written over the OBD plug; others need Boot mode - opening the ECU and bridging a flash pin to ground (commonly pin 24 or pin 20/28 depending on the board). That is a bench operation, not something the cable does by itself.
- The cable has no EEPROM/immobiliser read function and no checksum correction of its own; both are software features. Do not claim them for the hardware.

## Protocols

| Protocol | What it is |
| --- | --- |
| K-line (ISO 9141-2 physical layer) | Single-wire 10.4 kbaud line on OBD pin 7. The 1260 uses K-line for flash access, not for generic OBD-II PIDs. |
| KWP2000 (manufacturer flash sessions) | Many EDC15/EDC16 and ME7 ECUs use KWP2000-style session/security access before flash read/write. |
| Boot mode (bench) | The ECU's bootstrap loader is enabled by grounding a specific pin; the cable then talks to the flash chip through the ECU's own processor. |
| Not CAN / UDS | No ISO 15765 CAN, no UDS. That is the hard limit of this model. |

## Coverage

- Bosch diesel: EDC15 C2/C3/C4/C5/C6/C7/P/VM, EDC16 C8/C9/C31/C34/C39/U1/U31 - older software revisions only.
- Bosch petrol: ME7.1, ME7.1.1, ME7.5, ME7.2.x, ME7.3.x (some in Boot mode), M2.1, M5.2, ME2.1, ME744/ME745.
- Siemens: MS41/MS42/MS43, MSS50/52/53/54, SID 801/804/806/881, Sirius 32/34.
- Marelli: IAW 48P2, 49F, 4AF, 59F, 5NF. Delphi: DDCR.
- Typical cars: VW/Audi/Seat/Skoda 1.9 TDI PD and 1.8T (about 1998-2007), BMW E36/E46/E39/E53, PSA HDi, Fiat/Alfa JTD, and similar European diesels and petrols of the period.
- Published 1260 car lists also include Ford, Honda, Chrysler/Jeep, Smart, Volvo, Porsche and others for specific ECU codes. Those lists are software-dependent - treat them as "known to work with the classic 1260 software", not as a guarantee for this unit.

## Software and drivers

| Item | Note |
| --- | --- |
| EOBD2 / Galletto "New Serial" flasher | The classic Windows tool for this cable. It reads and writes flash, and may recalculate checksums depending on version. |
| Driver note | The classic software is happiest with the older FTDI driver and a COM port below COM10. If the software cannot see the cable, roll the FTDI driver back. |
| Windows | Most 1260 software is 32-bit and predates Windows 11. A Windows 7/10 32-bit VM is the pragmatic way to run it on a modern PC. |
| Licence / source | The software is third-party and its redistribution status is unclear. Do not bundle or link a download until the licence is confirmed. |

## Setup procedure

1. Install the FTDI driver and confirm the port in Device Manager (first unit COM4).
2. Keep the port below COM10; change it in Port Settings > Advanced if needed.
3. If the flasher cannot find the interface, install the older FTDI driver supplied with the cable and stop Windows from updating it.
4. Connect a battery charger or stable 12 V supply to the car - a flash write must not lose power.
5. Plug into the OBD port, ignition ON, engine off.
6. In the software select the ECU family, then READ first and save the original binary.
7. Only then write; keep the laptop awake and do not touch the cable until the write completes.

## Test status

| Check | Result |
| --- | --- |
| USB identity | PASS on first unit - EOBD2, 0403:6001, serial 47514789, COM4, driver OK. |
| ELM327 probe | No reply at four baud rates - expected. |
| Read test | NOT RUN - read a known supported ECU and compare the file size/checksum. |
| Write test | NOT RUN - do not write to a customer car before a bench ECU test. |
| Boot mode | NOT RUN - needs a sacrificial ECU and the correct pin bridge. |
| Visual | No photos yet. |

## Packaging and labelling

- Anti-static bag + padded box; the OBD plug is the fragile part.
- Include a card with: driver/COM-port advice, "read and save the original first", battery-charger warning, and the K-line-only limit.
- Do not include or link the flashing software until its licence is settled.
- If selling as a tuning tool, add an emissions-compliance notice to the listing.

## Sourcing and pricing notes

- Commodity 1260 design with an FT232R; the "EOBD2" string is the compatibility hook.
- Suppliers vary in chip (FT232R vs clone) and in whether the case is moulded or glued. Ask for a board photo and the USB descriptor before reordering.
- Suggested $29.99 is a placeholder; comparable 1260 cables sell widely, so price against the tested-and-documented story rather than the hardware alone.
- No unit cost, MOQ or lead time recorded.

## Compliance and naming

- This is a flashing tool. Under the US Clean Air Act, tampering with emissions controls and manufacturing/selling defeat devices is illegal; EPA has explicitly said OBD-affecting conduct can be enforced regardless of measured emissions.
- Selling the cable is lawful; marketing it for emissions delete, DPF/EGR removal or "off-road only" tuning is where sellers get into trouble. Keep the listing diagnostic/repair framed and state that users must comply with local law.
- "Galletto" and "EOBD2" are third-party names; describe the product as compatible, not branded.
- Do not claim checksum correction, immobiliser support or ECU coverage that has not been tested.

## Open questions

- [ ] Which exact software version and licence applies?
- [ ] Does it read a known EDC15/EDC16 ECU, and what file size/checksum comes back?
- [ ] Is a bench Boot-mode test possible, and on which sacrificial ECU?
- [ ] Chip marking - genuine FT232R or clone?
- [ ] Measured cable length, shell colour, photos.
- [ ] Unit cost, MOQ, units on hand, retail price.

## Sources

- [FT232R datasheet (FTDI, v2.07)](https://cdn-shop.adafruit.com/datasheets/DS_FT232R.pdf)
- [Galletto 1260 ECU list (obd247)](https://obd247.com/products/galletto-1260-obd2-eobd-ecu-chip-tuning-scanner-remap-flasher-programmer-tool)
- [Galletto 1260 pinout discussion](https://binunlock.com/t/galletto-1260-cable-pinout.1755)
- [EPA tampering / defeat devices](https://www.epa.gov/enforcement/tampering-and-aftermarket-defeat-devices)

## Catalog record

```csv
id,name,chip,vid_pid,units_tested,status,price_usd,suggested_price_usd
galletto-1260,EOBD2 Galletto 1260 USB ECU flasher cable,FTDI FT232R,0403:6001,0,draft,,29.99
```

*Generated from `tools/product_details.py` and `catalog.csv`. Do not hand-edit; edit the source and rebuild.*
