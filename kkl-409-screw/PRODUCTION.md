# KKL 409.1 USB K-Line OBD2 Cable with LED - production detail sheet

**Product ID:** `kkl-409-screw` · **SKU:** OBD-KKL409-LED · **Status:** draft · **Units tested:** 0 · **Price:** not set

**Short sheet:** [`SHEET.md`](SHEET.md) · **Datasheet:** [`kkl-409-screw-datasheet.pdf`](kkl-409-screw-datasheet.pdf) · **Store slug:** `kkl-409-usb-k-line-cable-led`

> The same K-line job in a screw-assembled shell with an LED.

## At a glance

| | |
| --- | --- |
| Role | USB to OBD-II K-line diagnostic interface (KL / KKL 409.1 type) |
| USB chip | FTDI FT232R - stated for the model, NOT yet confirmed on a unit |
| USB ID | 0403:6001 - stated, NOT yet confirmed on a unit |
| First unit | No Identify-Cable.bat report yet |
| Vehicle side | OBD-II / SAE J1962 16-pin male |
| Protocols | ISO 9141-2, ISO 14230-4 KWP2000, VW KW1281 |
| Power | USB bus power for the chip; +12 V on OBD pin 16 for the K-line driver |
| Software | VCDS-Lite, VAG-COM 311 / 409.1-era tools, generic KKL software |
| Status | Draft - chip stated, no unit report, no price |

## Identity and provenance

| Field | Value |
| --- | --- |
| Product ID | kkl-409-screw |
| SKU | OBD-KKL409-LED |
| Folder | kkl-409-screw/ |
| Shell | Translucent red, four Phillips screws, small red LED under the label |
| Label | "VAG KKL" |
| Cable colour | Red translucent USB cable |
| USB descriptor | Stated FT232R USB UART, 0403:6001 - confirm with Identify-Cable.bat |
| First-unit serial | Not recorded |
| First-unit COM port | Not recorded |
| Driver seen | Not recorded |
| Measured length | Not measured yet |
| Units on hand | Not recorded |

## Hardware notes

- Same electrical idea as the clip-shell cable: a USB-serial bridge plus a K-line driver on OBD pin 7, with the L-line optionally on pin 15.
- The screw shell is a practical advantage: four Phillips screws let you photograph both sides of the board, read the chip marking and check solder joints without destroying the case.
- The FT232R was stated for the model (same family as the clip unit) but has not been read from this unit. Treat every USB fact here as provisional until the first report.
- If the board turns out to be CH340/CH341 instead of FTDI, the driver story changes (CH340 needs the WCH driver on some Windows builds) and the listing must be corrected before publishing.

## Protocols

| Protocol | What it is |
| --- | --- |
| ISO 9141-2 | 10.4 kbaud K-line on pin 7, optional L-line wake-up on pin 15. |
| ISO 14230-4 KWP2000 | Richer message layer on the same K-line physical layer. |
| VW KW1281 / KWP1281 | Older VAG module protocol for engine, ABS, airbag and convenience modules. |
| KWP2000 for non-VAG | Where the software has definitions for Fiat/Alfa and similar K-line cars. |

## Coverage

- Same expected coverage as the clip-shell KKL: VW/Audi/Seat/Skoda K-line cars roughly 1996-2005, some to 2007, plus other ISO 9141-2 / KWP2000 cars of that era.
- Not for CAN, UDS, J1850 PWM/VPW or ELM327 apps.
- Coverage is an expectation for the model, not a tested claim for this unit.

## Software and drivers

| Item | Note |
| --- | --- |
| VCDS-Lite (Ross-Tech) | Compatible in principle with third-party K-line interfaces; test this unit first. |
| VAG-COM 311 / 409.1-era tools | Old releases only scan COM1-COM4. |
| Generic KKL / K-line software | Any COM-port tool that speaks KWP1281/KWP2000/ISO 9141-2. |
| FTDI VCP driver | Only if the unit really has an FTDI chip - confirm before telling buyers which driver to install. |

## Setup procedure

1. Plug in, open Device Manager and read the actual chip name and COM port.
2. If it is FTDI: set Latency Timer to 1 ms and keep the port in COM1-COM4.
3. Select the COM port in the diagnostic software.
4. Plug into the car, ignition ON.
5. Run the software's interface test before opening a module.

## Test status

| Check | Result |
| --- | --- |
| USB identity | NOT RUN - this is the first thing to do; the chip is only stated so far. |
| K-line echo | NOT RUN - 12 V on pin 16 plus echo jig. |
| Car test | NOT RUN. |
| Visual / label | Photos taken; label reads "VAG KKL"; red LED visible under the label. |
| Board inspection | NOT DONE - remove the four screws and photograph the chip marking. |

## Packaging and labelling

- Same as the clip unit: anti-static bag, padded mailer, one-page setup card.
- Note the LED behaviour on the card once it is observed (power only, or K-line activity).
- Keep the screws in a small bag if the unit ships with the shell opened for inspection.

## Sourcing and pricing notes

- Commodity KKL design; the screw shell and LED are the visible differences from the clip unit.
- Confirm the chip before reordering - suppliers often swap FTDI for CH340 without changing the shell.
- Market reference: similar KKL 409.1 cables list about $13-27 on Newegg (Nov 2026); suggested $19.99.
- No unit cost, MOQ or lead time recorded.
- Market reference from `catalog.csv`: Similar KKL 409.1 cables list for about $13-27 on Newegg (Nov 2026).

## Compliance and naming

- CE mark / label claims belong to the factory until verified.
- VAG-COM / VCDS / Ross-Tech are trademarks - compatibility wording only.
- Diagnostic use only; emissions tampering law applies to what the user does with the data.
- Do not describe the LED as a "K-line activity" indicator until it is observed doing that.

## Open questions

- [ ] What chip is actually on the board (FT232R, CH340, other)?
- [ ] What USB descriptor and serial does the unit report?
- [ ] Does the LED indicate power only or K-line traffic?
- [ ] Measured cable length and OBD plug style.
- [ ] K-line echo and car test results.
- [ ] Unit cost, MOQ, units on hand and retail price.

## Sources

- [FT232R datasheet (FTDI, v2.07)](https://cdn-shop.adafruit.com/datasheets/DS_FT232R.pdf)
- [ISO 9141 / K-line technical deep dive](https://testerpresent.com.au/DiagInfo/kline_iso9141_deep_dive.pdf)
- [Ross-Tech VCDS-Lite](https://www.ross-tech.com/vcds-lite/)

## Catalog record

```csv
id,name,chip,vid_pid,units_tested,status,price_usd,suggested_price_usd
kkl-409-screw,KKL 409.1 USB K-line cable (screw shell, LED),FTDI FT232R (stated for the model; confirm on a unit),0403:6001 (stated; confirm),0,draft,,19.99
```

*Generated from `tools/product_details.py` and `catalog.csv`. Do not hand-edit; edit the source and rebuild.*
