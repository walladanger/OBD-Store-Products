# VAG CAN PRO 5.5.1-Compatible USB Diagnostic Interface (CAN, UDS, K-line) - production detail sheet

**Product ID:** `vag-can-pro` · **SKU:** OBD-VCP551-245 · **Status:** draft · **Units tested:** 0 · **Price:** not set

**Short sheet:** [`SHEET.md`](SHEET.md) · **Datasheet:** [`vag-can-pro-datasheet.pdf`](vag-can-pro-datasheet.pdf) · **Store slug:** `vag-can-pro-compatible-usb-interface`

> VAG-group diagnostics across K-line, CAN TP2.0 and UDS in one interface.

## At a glance

| | |
| --- | --- |
| Role | USB diagnostic interface for VW/Audi/Seat/Skoda (VCP VAG CAN PRO 5.5.1 type) |
| USB chip | FTDI FT245R USB FIFO + on-board protocol microcontroller |
| USB ID | 0403:6001, name "FT245R USB FIFO", serial A90QMD53, COM5 |
| Vehicle side | OBD-II / SAE J1962 16-pin male |
| Protocols | CAN TP2.0, UDS (ISO 14229), KWP2000, K-line (ISO 9141) |
| Software | VAG CAN PRO 5.5.1 (third-party; some kits need a USB licence dongle) |
| Coverage | VAG roughly 1996 to mid-2010s, including early MQB |
| Status | Draft - identity checked, no car test, no price |

## Identity and provenance

| Field | Value |
| --- | --- |
| Product ID | vag-can-pro |
| SKU | OBD-VCP551-245 |
| Folder | vag-can-pro/ |
| Shell | Moulded OBD plug with electronics in the shell; exact colour not recorded |
| USB descriptor | FT245R USB FIFO, VID:PID 0403:6001 |
| First-unit serial | A90QMD53 |
| First-unit COM port | COM5 (Windows 11) |
| Driver seen | FTDI, installed automatically, status OK |
| Measured length | Not measured |
| Units on hand | Not recorded |

## Hardware notes

- The FT245R is a USB-to-parallel FIFO bridge, not a UART: 8 data lines plus RD#/WR#/TXE#/RXF# handshake, up to 1 Mbyte/s with the D2XX driver (about 300 kB/s with VCP), 128-byte receive and 256-byte transmit buffers.
- That FIFO feeds a microcontroller that implements the actual vehicle protocols. This is why the interface can do CAN TP2.0 and UDS while a KKL cable cannot: the protocol timing is in the on-board firmware, not in a PC serial driver.
- The FT245R also has an FTDIChip-ID security-dongle feature. Some VCP kits use a separate USB licence dongle instead; whether this unit needs one is not yet confirmed.
- Because the microcontroller does the work, the PC sees a serial port but the data is not human-readable OBD text - only VCP software (or compatible tools) can drive it.

## Protocols

| Protocol | What it is |
| --- | --- |
| CAN TP2.0 (ISO 15765-2 transport) | VAG's CAN transport for older CAN modules; used on A4 B7, A6 4F, A8 4E, Q7 and others. |
| UDS (ISO 14229) | The newer diagnostic protocol on B8/A5/Q5, Golf VI/VII, Octavia II/III and other MQB-era modules. |
| KWP2000 | Older VAG modules over K-line or CAN. |
| K-line / KWP1281 (ISO 9141 physical) | 1990s and early-2000s VAG modules, including the non-CAN part of B7 A4 diagnostics. |

## Coverage

- VW/Audi/Seat/Skoda roughly 1990/1996 to mid-2010s. Published VCP lists include Audi A2/A3 8P/A4 B7 8E/A4 B8 8K/A5/A6 4F/A8 4E/Q3/Q5/Q7/TT 8J, Golf III-VII, Passat B5/B6, Bora, Polo, Touran, T5, New Beetle, Octavia II/III and SEAT Ibiza/Cordero/Leon generations.
- Some listings also mention Mercedes Sprinter (VW Crafter) engine/immobiliser only.
- Limits: newest MQB/MLB-Evo and gateway-protected models may need newer software; the module list depends on the VCP version and the car's gateway.
- Not for non-VAG makes (except the Crafter/Sprinter note), not for ELM327 apps, not for VCDS or ODIS.

## Software and drivers

| Item | Note |
| --- | --- |
| VAG CAN PRO 5.5.1 | The matching third-party suite. Run as administrator. Reported to prefer Windows XP/7; some builds work on 32/64-bit Windows 10, but Windows 11 is not officially supported - a VM is the safe route. |
| Licence dongle | Some kits ship with a USB dongle; without it the software may run in demo mode. Confirm what this unit needs before selling. |
| VCP driver folder | If Device Manager shows FT245R USB FIFO with a warning, point the driver update at the driver folder that comes with the software. |
| Not VCDS / ODIS | The hardware is not a Ross-Tech or factory interface and will not work with those programs. |

## Setup procedure

1. Install VCP 5.5.1 (for example to C:\vcp6) and its driver folder.
2. Plug in the interface; check Device Manager for FT245R USB FIFO / USB Serial Port (COMx).
3. Plug in the licence dongle if the kit has one.
4. Connect to the car's OBD port, ignition ON, engine off.
5. Run vagcanpro.exe as administrator and let it detect the interface.
6. Select the control module, read and save the original coding before changing anything.

## Test status

| Check | Result |
| --- | --- |
| USB identity | PASS on first unit - FT245R USB FIFO, 0403:6001, serial A90QMD53, COM5, driver OK. |
| Software start | NOT RUN - needs the VCP install and licence/dongle check. |
| K-line module read | NOT RUN - read one module on a known K-line car. |
| CAN TP2.0 read | NOT RUN - read one module on a known CAN car. |
| UDS read | NOT RUN - read one module on a known UDS car. |
| Coding backup | NOT RUN - read and save coding before any write test. |
| Visual | No photos yet. |

## Packaging and labelling

- Padded box; include the interface, any dongle, and a software/driver card.
- State clearly which software version the unit is sold for, and whether a dongle is included.
- Add a "save the original coding first" card and the Windows-version caveat.
- Do not ship a download link for third-party software unless its licence allows it.

## Sourcing and pricing notes

- Higher unit cost than the KKL/Galletto cables; the value is the microcontroller firmware and the VCP software compatibility.
- Confirm whether the kit includes the USB dongle - that changes both cost and the listing.
- AliExpress listings put VCP 5.5.1 kits around $100-200 (Nov 2026); suggested $44.99 assumes a cable-only kit and must be re-checked against the actual unit cost.
- Ask the supplier for the firmware version and the supported-car list that matches this batch.

## Compliance and naming

- "VAG CAN PRO", "VCP", "VCDS" and "ODIS" are third-party marks; describe compatibility, do not rebrand.
- Coding and adaptation changes can alter how the car behaves (lighting, comfort, safety systems). The listing must tell buyers to save original coding and to keep changes road-legal.
- Emissions-related coding/flash changes fall under tampering law; do not market emissions delete.
- Software licensing: the VCP suite is third-party; do not redistribute it without permission.

## Open questions

- [ ] Does this unit include a licence dongle, and does the software run without it?
- [ ] Exact firmware/protocol version of the on-board microcontroller.
- [ ] Does it read a K-line module, a CAN TP2.0 module and a UDS module? Which cars?
- [ ] Windows version that actually works (XP/7 VM vs Windows 10/11).
- [ ] Measured cable length, shell colour, photos.
- [ ] Unit cost, MOQ, units on hand, retail price.

## Sources

- [FT245R datasheet (FTDI, v2.15)](https://ftdichip.com/wp-content/uploads/2020/08/DS_FT245R.pdf)
- [VCP VAG CAN PRO product page (VXDAS)](https://www.vxdas.com/products/vcp-vag-can-pro)
- [VCP supported-car list (obd2.market)](https://obd2.market/product/vag-can-pro)

## Catalog record

```csv
id,name,chip,vid_pid,units_tested,status,price_usd,suggested_price_usd
vag-can-pro,VCP VAG CAN PRO V5.5.1 USB diagnostic cable,FTDI FT245R (USB FIFO) + protocol microcontroller,0403:6001,0,draft,,44.99
```

*Generated from `tools/product_details.py` and `catalog.csv`. Do not hand-edit; edit the source and rebuild.*
