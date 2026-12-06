# KKL 409.1 USB K-Line OBD2 Cable, FTDI FT232R - production detail sheet

**Product ID:** `kkl-409-clip` · **SKU:** OBD-KKL409-FT · **Status:** draft · **Units tested:** 0 · **Price:** not set

**Short sheet:** [`SHEET.md`](SHEET.md) · **Datasheet:** [`kkl-409-clip-datasheet.pdf`](kkl-409-clip-datasheet.pdf) · **Store slug:** `kkl-409-usb-k-line-cable-ftdi`

> K-line diagnostic passthrough for VAG cars of the pre-CAN era.

## At a glance

| | |
| --- | --- |
| Role | USB to OBD-II K-line diagnostic interface (KL / KKL 409.1 type) |
| USB chip | FTDI FT232R (FT232RL / FT232RQ family) |
| USB ID | 0403:6001, name "FT232R USB UART", REV 0600 |
| First unit | Serial AM6KP9MU, COM3, Windows 11, driver OK (2026-11-27) |
| Vehicle side | OBD-II / SAE J1962 16-pin male |
| Protocols | ISO 9141-2, ISO 14230-4 KWP2000, VW KW1281 |
| Power | USB bus power for the chip; +12 V on OBD pin 16 for the K-line driver |
| Software | VCDS-Lite, VAG-COM 311 / 409.1-era tools, generic KKL software |
| Status | Draft - identity checked, no unit report, no price |

## Identity and provenance

| Field | Value |
| --- | --- |
| Product ID | kkl-409-clip |
| SKU | OBD-KKL409-FT |
| Folder | kkl-409-clip/ |
| Shell | Translucent red, snap-fit, no screws, red status LED |
| Label | "KKL VAG-COM for 409.1" with a CE mark |
| Cable colour | Red translucent USB cable |
| USB descriptor | FT232R USB UART, VID:PID 0403:6001, REV 0600 |
| First-unit serial | AM6KP9MU |
| First-unit COM port | COM3 (Windows 11) |
| Driver seen | FTDI VCP, installed by Windows, status OK |
| Latency timer | 16 ms stock; 1 ms recommended for K-line work |
| Measured length | Not measured yet |
| Units on hand | Not recorded |

## Hardware notes

- The FT232R is a single-chip USB-to-UART bridge: USB 2.0 Full Speed, 300 baud to 3 Mbaud, 128-byte receive and 256-byte transmit buffers, integrated 1024-bit EEPROM for descriptors, integrated clock (no crystal), 3.3 V to 5.25 V supply.
- The EEPROM is what makes the cable say "FT232R USB UART" and carry serial AM6KP9MU. It can be reprogrammed with FTDI's utility, which is why a clone can be made to look like any other FTDI cable - the descriptor is not proof of a genuine chip.
- A K-line interface needs more than a UART: the car's K-line idles at battery voltage and is pulled low open-drain, so the board needs a level shifter / transceiver (often an optocoupler or a chip such as L9637D, MC33290 or a discrete transistor stage) between the FT232R and OBD pins.
- The usual KKL 409.1 board also carries the L-line wake-up path and reverse-battery protection. Exact parts on this board are not documented yet; the shell is snap-fit and can be opened for photos.
- Because it is a "dumb" passthrough, all protocol timing lives in the PC software. The cable does not answer ELM327 AT commands - the 2026-11-27 bench check confirmed no reply to ATZ/ATI, which is expected and not a fault.

## Protocols

| Protocol | What it is |
| --- | --- |
| ISO 9141-2 | 10.4 kbaud single-wire K-line on pin 7, optional L-line on pin 15; the classic pre-2000 OBD-II / VAG diagnostic layer. 5-baud address, then 10.4 kbaud data. |
| ISO 14230-4 KWP2000 | Same physical layer as ISO 9141-2 but with a richer message format; used by many VAG modules and other European cars up to about 2007. |
| VW KW1281 | VAG's older proprietary K-line protocol (also called KWP1281) used by engine, ABS, airbag, central locking and instrument modules on 1990s/early-2000s cars. |
| KWP2000 over K-line | Some non-VAG K-line cars (Fiat, Alfa, some Asian models) use KWP2000; generic KKL software can reach them where the software has the definitions. |

## Coverage

- VW, Audi, Seat and Skoda with K-line diagnostics, roughly 1996-2005; some models kept K-line to 2007.
- Classic examples: Golf III/IV, Passat B5, Bora, Polo, New Beetle, Audi A3 8L, A4 B5, TT 8N, Seat Ibiza/Cordoba, Skoda Octavia I.
- Other OBD-II cars of the same era that use ISO 9141-2 or KWP2000 on pin 7, with the right software.
- Not for CAN cars: most VW/Audi from about 2005 (Golf V, Passat B6, Touran, Caddy 2K), every US-market car from model year 2008, and anything needing UDS.
- Not for SAE J1850 PWM/VPW (older Ford/GM), not for ELM327 phone apps, not for CAN-only modules.

## Software and drivers

| Item | Note |
| --- | --- |
| VCDS-Lite (Ross-Tech) | The free/lite edition is explicitly aimed at third-party K-line interfaces; the cable must be tested with it before the listing claims support. |
| VAG-COM 311 / 409.1-era releases | The software the "409.1" name comes from. Old 16-bit releases only scan COM1-COM4, so keep the FTDI port low. |
| Generic KKL / K-line tools | Any program that opens a plain COM port and speaks KWP1281, KWP2000 or ISO 9141-2. |
| FTDI VCP driver | Windows 10/11 install it automatically. If not: Device Manager > the device > Update driver > Search automatically, or install FTDI's CDM package. |

## Setup procedure

1. Plug the cable into a USB-A port and wait for the FTDI driver to load.
2. Device Manager > Ports (COM & LPT): note the COM number (first unit was COM3).
3. Port Properties > Port Settings > Advanced: set Latency Timer to 1 ms (stock 16 ms adds lag).
4. Keep the port in COM1-COM4 if you will use old VAG-COM releases.
5. Plug the OBD end into the car, ignition ON (engine off is fine for module reads).
6. In the software pick the COM port, run its interface test, then open a control module.

## Test status

| Check | Result |
| --- | --- |
| USB identity | PASS on first unit - 0403:6001, FT232R USB UART, serial AM6KP9MU, COM3, driver OK. |
| ELM327 probe | No reply to ATZ/ATI at 38400 - expected for a dumb KKL cable. |
| K-line echo | NOT RUN - needs 12 V on pin 16 and a loopback/echo jig; this is the gate for a unit report. |
| Car test | NOT RUN - connect to a known K-line VAG car and read one module. |
| Visual / label | Photos taken; label reads "KKL VAG-COM for 409.1" with CE mark. |

## Packaging and labelling

- One cable per anti-static bag, then a padded mailer or small box.
- Include a one-page card: what it is, the COM-port steps, latency-timer setting, and the K-line-only limitation.
- Label the bag with the SKU and the first-unit serial range if units are serialised.
- Do not ship in a plain envelope - the OBD plug and shell do not survive letter mail.

## Sourcing and pricing notes

- This is a commodity KKL 409.1 design sold under many names; the FT232R is the value-add over CH340-based clones because the FTDI driver is stable on Windows 10/11.
- Ask the supplier for the board photo and the chip marking before reordering: FT232R vs CH340 vs a cloned FTDI die changes the driver story and the support burden.
- Similar cables list around $13-27 on Newegg (Nov 2026), so the suggested $24.99 sits at the upper-middle of the market; the differentiator is the tested identity and the support card.
- No unit cost, MOQ or supplier is recorded yet - fill these in before setting a real price.
- Market reference from `catalog.csv`: Similar KKL 409.1 cables list for about $13-27 on Newegg (Nov 2026).

## Compliance and naming

- CE mark on the shell is the factory's claim, not a certificate held here.
- "VAG-COM", "VCDS" and "Ross-Tech" are Ross-Tech trademarks. Use them only as a factual compatibility statement ("works with VCDS-Lite"), never in the product name or logo.
- "KKL 409.1" is a generic industry designator, not a brand.
- The cable only reads/writes diagnostic data; it does not alter emissions software by itself. Emissions tampering law still applies to what the user does with it.
- Selling a diagnostic cable is not the same as selling software; do not bundle VCDS or VAG-COM without a licence.

## Open questions

- [ ] Board photo and chip marking - genuine FT232R or a clone?
- [ ] Measured cable length and connector type (straight or 90-degree OBD plug).
- [ ] Does it pass the K-line echo test, and on which car was it first proven?
- [ ] Does VCDS-Lite actually connect through it, and on which module?
- [ ] Unit cost, MOQ, lead time and units on hand.
- [ ] Retail price (currently blank; $24.99 is only a suggestion).

## Sources

- [FT232R datasheet (FTDI, v2.07)](https://cdn-shop.adafruit.com/datasheets/DS_FT232R.pdf)
- [ISO 9141 / K-line technical deep dive](https://testerpresent.com.au/DiagInfo/kline_iso9141_deep_dive.pdf)
- [Ross-Tech VCDS-Lite](https://www.ross-tech.com/vcds-lite/)
- [KKL 409.1 market listings (Newegg, Nov 2026)](https://www.newegg.com/)

## Catalog record

```csv
id,name,chip,vid_pid,units_tested,status,price_usd,suggested_price_usd
kkl-409-clip,KKL 409.1 USB K-line cable (clip shell),FTDI FT232R,0403:6001,0,draft,,24.99
```

*Generated from `tools/product_details.py` and `catalog.csv`. Do not hand-edit; edit the source and rebuild.*
