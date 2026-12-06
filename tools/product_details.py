# -*- coding: utf-8 -*-
"""
Verbose production detail for each OBD store product.

This is the long-form research record behind SHEET.md (short sheet) and the
designed one-page datasheet / product page. Keep research here, not in the
build script, so both outputs stay in sync.

Rules for edits:
  * Only record what is known or what a cited source says.
  * Anything not checked on a physical unit is marked "stated" / "unconfirmed".
  * units_tested and price stay in catalog.csv - never invent them here.
"""

DETAIL = {
    # ------------------------------------------------------------------ KKL clip
    "kkl-409-clip": {
        "tagline": "K-line diagnostic passthrough for VAG cars of the pre-CAN era.",
        "at_a_glance": [
            ("Role", "USB to OBD-II K-line diagnostic interface (KL / KKL 409.1 type)"),
            ("USB chip", "FTDI FT232R (FT232RL / FT232RQ family)"),
            ("USB ID", "0403:6001, name \"FT232R USB UART\", REV 0600"),
            ("First unit", "Serial AM6KP9MU, COM3, Windows 11, driver OK (2026-11-27)"),
            ("Vehicle side", "OBD-II / SAE J1962 16-pin male"),
            ("Protocols", "ISO 9141-2, ISO 14230-4 KWP2000, VW KW1281"),
            ("Power", "USB bus power for the chip; +12 V on OBD pin 16 for the K-line driver"),
            ("Software", "VCDS-Lite, VAG-COM 311 / 409.1-era tools, generic KKL software"),
            ("Status", "Draft - identity checked, no unit report, no price"),
        ],
        "identity": [
            ("Product ID", "kkl-409-clip"),
            ("SKU", "OBD-KKL409-FT"),
            ("Folder", "kkl-409-clip/"),
            ("Shell", "Translucent red, snap-fit, no screws, red status LED"),
            ("Label", "\"KKL VAG-COM for 409.1\" with a CE mark"),
            ("Cable colour", "Red translucent USB cable"),
            ("USB descriptor", "FT232R USB UART, VID:PID 0403:6001, REV 0600"),
            ("First-unit serial", "AM6KP9MU"),
            ("First-unit COM port", "COM3 (Windows 11)"),
            ("Driver seen", "FTDI VCP, installed by Windows, status OK"),
            ("Latency timer", "16 ms stock; 1 ms recommended for K-line work"),
            ("Measured length", "Not measured yet"),
            ("Units on hand", "Not recorded"),
        ],
        "hardware": [
            "The FT232R is a single-chip USB-to-UART bridge: USB 2.0 Full Speed, 300 baud to 3 Mbaud, "
            "128-byte receive and 256-byte transmit buffers, integrated 1024-bit EEPROM for descriptors, "
            "integrated clock (no crystal), 3.3 V to 5.25 V supply.",
            "The EEPROM is what makes the cable say \"FT232R USB UART\" and carry serial AM6KP9MU. It can be "
            "reprogrammed with FTDI's utility, which is why a clone can be made to look like any other FTDI "
            "cable - the descriptor is not proof of a genuine chip.",
            "A K-line interface needs more than a UART: the car's K-line idles at battery voltage and is "
            "pulled low open-drain, so the board needs a level shifter / transceiver (often an optocoupler "
            "or a chip such as L9637D, MC33290 or a discrete transistor stage) between the FT232R and OBD pins.",
            "The usual KKL 409.1 board also carries the L-line wake-up path and reverse-battery protection. "
            "Exact parts on this board are not documented yet; the shell is snap-fit and can be opened for photos.",
            "Because it is a \"dumb\" passthrough, all protocol timing lives in the PC software. The cable "
            "does not answer ELM327 AT commands - the 2026-11-27 bench check confirmed no reply to ATZ/ATI, "
            "which is expected and not a fault.",
        ],
        "protocols": [
            ("ISO 9141-2", "10.4 kbaud single-wire K-line on pin 7, optional L-line on pin 15; the classic "
                           "pre-2000 OBD-II / VAG diagnostic layer. 5-baud address, then 10.4 kbaud data."),
            ("ISO 14230-4 KWP2000", "Same physical layer as ISO 9141-2 but with a richer message format; "
                                    "used by many VAG modules and other European cars up to about 2007."),
            ("VW KW1281", "VAG's older proprietary K-line protocol (also called KWP1281) used by engine, "
                          "ABS, airbag, central locking and instrument modules on 1990s/early-2000s cars."),
            ("KWP2000 over K-line", "Some non-VAG K-line cars (Fiat, Alfa, some Asian models) use KWP2000; "
                                    "generic KKL software can reach them where the software has the definitions."),
        ],
        "coverage": [
            "VW, Audi, Seat and Skoda with K-line diagnostics, roughly 1996-2005; some models kept K-line to 2007.",
            "Classic examples: Golf III/IV, Passat B5, Bora, Polo, New Beetle, Audi A3 8L, A4 B5, TT 8N, "
            "Seat Ibiza/Cordoba, Skoda Octavia I.",
            "Other OBD-II cars of the same era that use ISO 9141-2 or KWP2000 on pin 7, with the right software.",
            "Not for CAN cars: most VW/Audi from about 2005 (Golf V, Passat B6, Touran, Caddy 2K), every "
            "US-market car from model year 2008, and anything needing UDS.",
            "Not for SAE J1850 PWM/VPW (older Ford/GM), not for ELM327 phone apps, not for CAN-only modules.",
        ],
        "software": [
            ("VCDS-Lite (Ross-Tech)", "The free/lite edition is explicitly aimed at third-party K-line "
                                      "interfaces; the cable must be tested with it before the listing claims support."),
            ("VAG-COM 311 / 409.1-era releases", "The software the \"409.1\" name comes from. Old 16-bit "
                                                 "releases only scan COM1-COM4, so keep the FTDI port low."),
            ("Generic KKL / K-line tools", "Any program that opens a plain COM port and speaks KWP1281, "
                                            "KWP2000 or ISO 9141-2."),
            ("FTDI VCP driver", "Windows 10/11 install it automatically. If not: Device Manager > the device > "
                                "Update driver > Search automatically, or install FTDI's CDM package."),
        ],
        "setup": [
            "Plug the cable into a USB-A port and wait for the FTDI driver to load.",
            "Device Manager > Ports (COM & LPT): note the COM number (first unit was COM3).",
            "Port Properties > Port Settings > Advanced: set Latency Timer to 1 ms (stock 16 ms adds lag).",
            "Keep the port in COM1-COM4 if you will use old VAG-COM releases.",
            "Plug the OBD end into the car, ignition ON (engine off is fine for module reads).",
            "In the software pick the COM port, run its interface test, then open a control module.",
        ],
        "tests": [
            ("USB identity", "PASS on first unit - 0403:6001, FT232R USB UART, serial AM6KP9MU, COM3, driver OK."),
            ("ELM327 probe", "No reply to ATZ/ATI at 38400 - expected for a dumb KKL cable."),
            ("K-line echo", "NOT RUN - needs 12 V on pin 16 and a loopback/echo jig; this is the gate for a unit report."),
            ("Car test", "NOT RUN - connect to a known K-line VAG car and read one module."),
            ("Visual / label", "Photos taken; label reads \"KKL VAG-COM for 409.1\" with CE mark."),
        ],
        "packaging": [
            "One cable per anti-static bag, then a padded mailer or small box.",
            "Include a one-page card: what it is, the COM-port steps, latency-timer setting, and the "
            "K-line-only limitation.",
            "Label the bag with the SKU and the first-unit serial range if units are serialised.",
            "Do not ship in a plain envelope - the OBD plug and shell do not survive letter mail.",
        ],
        "sourcing": [
            "This is a commodity KKL 409.1 design sold under many names; the FT232R is the value-add over "
            "CH340-based clones because the FTDI driver is stable on Windows 10/11.",
            "Ask the supplier for the board photo and the chip marking before reordering: FT232R vs CH340 "
            "vs a cloned FTDI die changes the driver story and the support burden.",
            "Similar cables list around $13-27 on Newegg (Nov 2026), so the suggested $24.99 sits at the "
            "upper-middle of the market; the differentiator is the tested identity and the support card.",
            "No unit cost, MOQ or supplier is recorded yet - fill these in before setting a real price.",
        ],
        "compliance": [
            "CE mark on the shell is the factory's claim, not a certificate held here.",
            "\"VAG-COM\", \"VCDS\" and \"Ross-Tech\" are Ross-Tech trademarks. Use them only as a factual "
            "compatibility statement (\"works with VCDS-Lite\"), never in the product name or logo.",
            "\"KKL 409.1\" is a generic industry designator, not a brand.",
            "The cable only reads/writes diagnostic data; it does not alter emissions software by itself. "
            "Emissions tampering law still applies to what the user does with it.",
            "Selling a diagnostic cable is not the same as selling software; do not bundle VCDS or VAG-COM "
            "without a licence.",
        ],
        "open_questions": [
            "Board photo and chip marking - genuine FT232R or a clone?",
            "Measured cable length and connector type (straight or 90-degree OBD plug).",
            "Does it pass the K-line echo test, and on which car was it first proven?",
            "Does VCDS-Lite actually connect through it, and on which module?",
            "Unit cost, MOQ, lead time and units on hand.",
            "Retail price (currently blank; $24.99 is only a suggestion).",
        ],
        "sources": [
            ("FT232R datasheet (FTDI, v2.07)", "https://cdn-shop.adafruit.com/datasheets/DS_FT232R.pdf"),
            ("ISO 9141 / K-line technical deep dive", "https://testerpresent.com.au/DiagInfo/kline_iso9141_deep_dive.pdf"),
            ("Ross-Tech VCDS-Lite", "https://www.ross-tech.com/vcds-lite/"),
            ("KKL 409.1 market listings (Newegg, Nov 2026)", "https://www.newegg.com/"),
        ],
    },

    # ----------------------------------------------------------------- KKL screw
    "kkl-409-screw": {
        "tagline": "The same K-line job in a screw-assembled shell with an LED.",
        "at_a_glance": [
            ("Role", "USB to OBD-II K-line diagnostic interface (KL / KKL 409.1 type)"),
            ("USB chip", "FTDI FT232R - stated for the model, NOT yet confirmed on a unit"),
            ("USB ID", "0403:6001 - stated, NOT yet confirmed on a unit"),
            ("First unit", "No Identify-Cable.bat report yet"),
            ("Vehicle side", "OBD-II / SAE J1962 16-pin male"),
            ("Protocols", "ISO 9141-2, ISO 14230-4 KWP2000, VW KW1281"),
            ("Power", "USB bus power for the chip; +12 V on OBD pin 16 for the K-line driver"),
            ("Software", "VCDS-Lite, VAG-COM 311 / 409.1-era tools, generic KKL software"),
            ("Status", "Draft - chip stated, no unit report, no price"),
        ],
        "identity": [
            ("Product ID", "kkl-409-screw"),
            ("SKU", "OBD-KKL409-LED"),
            ("Folder", "kkl-409-screw/"),
            ("Shell", "Translucent red, four Phillips screws, small red LED under the label"),
            ("Label", "\"VAG KKL\""),
            ("Cable colour", "Red translucent USB cable"),
            ("USB descriptor", "Stated FT232R USB UART, 0403:6001 - confirm with Identify-Cable.bat"),
            ("First-unit serial", "Not recorded"),
            ("First-unit COM port", "Not recorded"),
            ("Driver seen", "Not recorded"),
            ("Measured length", "Not measured yet"),
            ("Units on hand", "Not recorded"),
        ],
        "hardware": [
            "Same electrical idea as the clip-shell cable: a USB-serial bridge plus a K-line driver on OBD pin 7, "
            "with the L-line optionally on pin 15.",
            "The screw shell is a practical advantage: four Phillips screws let you photograph both sides of the "
            "board, read the chip marking and check solder joints without destroying the case.",
            "The FT232R was stated for the model (same family as the clip unit) but has not been read from this "
            "unit. Treat every USB fact here as provisional until the first report.",
            "If the board turns out to be CH340/CH341 instead of FTDI, the driver story changes (CH340 needs the "
            "WCH driver on some Windows builds) and the listing must be corrected before publishing.",
        ],
        "protocols": [
            ("ISO 9141-2", "10.4 kbaud K-line on pin 7, optional L-line wake-up on pin 15."),
            ("ISO 14230-4 KWP2000", "Richer message layer on the same K-line physical layer."),
            ("VW KW1281 / KWP1281", "Older VAG module protocol for engine, ABS, airbag and convenience modules."),
            ("KWP2000 for non-VAG", "Where the software has definitions for Fiat/Alfa and similar K-line cars."),
        ],
        "coverage": [
            "Same expected coverage as the clip-shell KKL: VW/Audi/Seat/Skoda K-line cars roughly 1996-2005, "
            "some to 2007, plus other ISO 9141-2 / KWP2000 cars of that era.",
            "Not for CAN, UDS, J1850 PWM/VPW or ELM327 apps.",
            "Coverage is an expectation for the model, not a tested claim for this unit.",
        ],
        "software": [
            ("VCDS-Lite (Ross-Tech)", "Compatible in principle with third-party K-line interfaces; test this unit first."),
            ("VAG-COM 311 / 409.1-era tools", "Old releases only scan COM1-COM4."),
            ("Generic KKL / K-line software", "Any COM-port tool that speaks KWP1281/KWP2000/ISO 9141-2."),
            ("FTDI VCP driver", "Only if the unit really has an FTDI chip - confirm before telling buyers which driver to install."),
        ],
        "setup": [
            "Plug in, open Device Manager and read the actual chip name and COM port.",
            "If it is FTDI: set Latency Timer to 1 ms and keep the port in COM1-COM4.",
            "Select the COM port in the diagnostic software.",
            "Plug into the car, ignition ON.",
            "Run the software's interface test before opening a module.",
        ],
        "tests": [
            ("USB identity", "NOT RUN - this is the first thing to do; the chip is only stated so far."),
            ("K-line echo", "NOT RUN - 12 V on pin 16 plus echo jig."),
            ("Car test", "NOT RUN."),
            ("Visual / label", "Photos taken; label reads \"VAG KKL\"; red LED visible under the label."),
            ("Board inspection", "NOT DONE - remove the four screws and photograph the chip marking."),
        ],
        "packaging": [
            "Same as the clip unit: anti-static bag, padded mailer, one-page setup card.",
            "Note the LED behaviour on the card once it is observed (power only, or K-line activity).",
            "Keep the screws in a small bag if the unit ships with the shell opened for inspection.",
        ],
        "sourcing": [
            "Commodity KKL design; the screw shell and LED are the visible differences from the clip unit.",
            "Confirm the chip before reordering - suppliers often swap FTDI for CH340 without changing the shell.",
            "Market reference: similar KKL 409.1 cables list about $13-27 on Newegg (Nov 2026); suggested $19.99.",
            "No unit cost, MOQ or lead time recorded.",
        ],
        "compliance": [
            "CE mark / label claims belong to the factory until verified.",
            "VAG-COM / VCDS / Ross-Tech are trademarks - compatibility wording only.",
            "Diagnostic use only; emissions tampering law applies to what the user does with the data.",
            "Do not describe the LED as a \"K-line activity\" indicator until it is observed doing that.",
        ],
        "open_questions": [
            "What chip is actually on the board (FT232R, CH340, other)?",
            "What USB descriptor and serial does the unit report?",
            "Does the LED indicate power only or K-line traffic?",
            "Measured cable length and OBD plug style.",
            "K-line echo and car test results.",
            "Unit cost, MOQ, units on hand and retail price.",
        ],
        "sources": [
            ("FT232R datasheet (FTDI, v2.07)", "https://cdn-shop.adafruit.com/datasheets/DS_FT232R.pdf"),
            ("ISO 9141 / K-line technical deep dive", "https://testerpresent.com.au/DiagInfo/kline_iso9141_deep_dive.pdf"),
            ("Ross-Tech VCDS-Lite", "https://www.ross-tech.com/vcds-lite/"),
        ],
    },

    # ------------------------------------------------------------- Galletto 1260
    "galletto-1260": {
        "tagline": "A K-line ECU flash cable for the pre-CAN tuning era - not a scan tool.",
        "at_a_glance": [
            ("Role", "USB to OBD-II K-line ECU flash read/write interface (EOBD2 / Galletto 1260 type)"),
            ("USB chip", "FTDI FT232R with the USB name \"EOBD2\""),
            ("USB ID", "0403:6001, serial 47514789, COM4"),
            ("Vehicle side", "OBD-II / SAE J1962 16-pin male"),
            ("Protocol", "K-line on OBD pin 7; some ECUs need Boot mode on the bench"),
            ("ECUs", "Bosch EDC15/EDC16/ME7/M2.1/M5.2, Siemens MS4x/MSS5x/SID, Marelli IAW, Delphi DDCR"),
            ("Software", "EOBD2-type \"New Serial\" flasher - licensing/source to confirm"),
            ("Status", "Draft - identity checked, no read/write test, no price"),
        ],
        "identity": [
            ("Product ID", "galletto-1260"),
            ("SKU", "OBD-GAL1260-FT"),
            ("Folder", "galletto-1260/"),
            ("Shell / cable", "Moulded OBD plug, USB-A tail; exact shell colour not recorded"),
            ("USB descriptor", "EOBD2, VID:PID 0403:6001"),
            ("First-unit serial", "47514789"),
            ("First-unit COM port", "COM4 (Windows 11)"),
            ("Driver seen", "FTDI 2.12.36.20 installed by Windows Update, status OK"),
            ("ELM327 probe", "No reply at 9600 / 10400 / 38400 / 115200 - expected"),
            ("Measured length", "Not measured; listings of this model often state about 1.25 m"),
            ("Units on hand", "Not recorded"),
        ],
        "hardware": [
            "The FT232R is configured with the USB product string \"EOBD2\", which is how EOBD2-type flashing "
            "software recognises the cable. The string lives in the FT232R's 1024-bit EEPROM.",
            "Data path: USB -> FT232R UART -> K-line transceiver -> OBD pin 7 -> ECU diagnostic line. The cable "
            "is a bridge; the flashing protocol and checksum handling live in the PC software.",
            "The 1260 is a K-line tool. ECUs that need CAN, or that are protected (Bosch MED17/EDC17, Simos 8+) "
            "are out of scope.",
            "Some ECUs can be read/written over the OBD plug; others need Boot mode - opening the ECU and "
            "bridging a flash pin to ground (commonly pin 24 or pin 20/28 depending on the board). That is a "
            "bench operation, not something the cable does by itself.",
            "The cable has no EEPROM/immobiliser read function and no checksum correction of its own; both are "
            "software features. Do not claim them for the hardware.",
        ],
        "protocols": [
            ("K-line (ISO 9141-2 physical layer)", "Single-wire 10.4 kbaud line on OBD pin 7. The 1260 uses "
                                                    "K-line for flash access, not for generic OBD-II PIDs."),
            ("KWP2000 (manufacturer flash sessions)", "Many EDC15/EDC16 and ME7 ECUs use KWP2000-style "
                                                       "session/security access before flash read/write."),
            ("Boot mode (bench)", "The ECU's bootstrap loader is enabled by grounding a specific pin; the "
                                  "cable then talks to the flash chip through the ECU's own processor."),
            ("Not CAN / UDS", "No ISO 15765 CAN, no UDS. That is the hard limit of this model."),
        ],
        "coverage": [
            "Bosch diesel: EDC15 C2/C3/C4/C5/C6/C7/P/VM, EDC16 C8/C9/C31/C34/C39/U1/U31 - older software revisions only.",
            "Bosch petrol: ME7.1, ME7.1.1, ME7.5, ME7.2.x, ME7.3.x (some in Boot mode), M2.1, M5.2, ME2.1, ME744/ME745.",
            "Siemens: MS41/MS42/MS43, MSS50/52/53/54, SID 801/804/806/881, Sirius 32/34.",
            "Marelli: IAW 48P2, 49F, 4AF, 59F, 5NF. Delphi: DDCR.",
            "Typical cars: VW/Audi/Seat/Skoda 1.9 TDI PD and 1.8T (about 1998-2007), BMW E36/E46/E39/E53, "
            "PSA HDi, Fiat/Alfa JTD, and similar European diesels and petrols of the period.",
            "Published 1260 car lists also include Ford, Honda, Chrysler/Jeep, Smart, Volvo, Porsche and others "
            "for specific ECU codes. Those lists are software-dependent - treat them as \"known to work with "
            "the classic 1260 software\", not as a guarantee for this unit.",
        ],
        "software": [
            ("EOBD2 / Galletto \"New Serial\" flasher", "The classic Windows tool for this cable. It reads and "
                                                        "writes flash, and may recalculate checksums depending on version."),
            ("Driver note", "The classic software is happiest with the older FTDI driver and a COM port below "
                            "COM10. If the software cannot see the cable, roll the FTDI driver back."),
            ("Windows", "Most 1260 software is 32-bit and predates Windows 11. A Windows 7/10 32-bit VM is the "
                        "pragmatic way to run it on a modern PC."),
            ("Licence / source", "The software is third-party and its redistribution status is unclear. Do not "
                                 "bundle or link a download until the licence is confirmed."),
        ],
        "setup": [
            "Install the FTDI driver and confirm the port in Device Manager (first unit COM4).",
            "Keep the port below COM10; change it in Port Settings > Advanced if needed.",
            "If the flasher cannot find the interface, install the older FTDI driver supplied with the cable "
            "and stop Windows from updating it.",
            "Connect a battery charger or stable 12 V supply to the car - a flash write must not lose power.",
            "Plug into the OBD port, ignition ON, engine off.",
            "In the software select the ECU family, then READ first and save the original binary.",
            "Only then write; keep the laptop awake and do not touch the cable until the write completes.",
        ],
        "tests": [
            ("USB identity", "PASS on first unit - EOBD2, 0403:6001, serial 47514789, COM4, driver OK."),
            ("ELM327 probe", "No reply at four baud rates - expected."),
            ("Read test", "NOT RUN - read a known supported ECU and compare the file size/checksum."),
            ("Write test", "NOT RUN - do not write to a customer car before a bench ECU test."),
            ("Boot mode", "NOT RUN - needs a sacrificial ECU and the correct pin bridge."),
            ("Visual", "No photos yet."),
        ],
        "packaging": [
            "Anti-static bag + padded box; the OBD plug is the fragile part.",
            "Include a card with: driver/COM-port advice, \"read and save the original first\", battery-charger "
            "warning, and the K-line-only limit.",
            "Do not include or link the flashing software until its licence is settled.",
            "If selling as a tuning tool, add an emissions-compliance notice to the listing.",
        ],
        "sourcing": [
            "Commodity 1260 design with an FT232R; the \"EOBD2\" string is the compatibility hook.",
            "Suppliers vary in chip (FT232R vs clone) and in whether the case is moulded or glued. Ask for a "
            "board photo and the USB descriptor before reordering.",
            "Suggested $29.99 is a placeholder; comparable 1260 cables sell widely, so price against the "
            "tested-and-documented story rather than the hardware alone.",
            "No unit cost, MOQ or lead time recorded.",
        ],
        "compliance": [
            "This is a flashing tool. Under the US Clean Air Act, tampering with emissions controls and "
            "manufacturing/selling defeat devices is illegal; EPA has explicitly said OBD-affecting conduct "
            "can be enforced regardless of measured emissions.",
            "Selling the cable is lawful; marketing it for emissions delete, DPF/EGR removal or "
            "\"off-road only\" tuning is where sellers get into trouble. Keep the listing diagnostic/repair "
            "framed and state that users must comply with local law.",
            "\"Galletto\" and \"EOBD2\" are third-party names; describe the product as compatible, not branded.",
            "Do not claim checksum correction, immobiliser support or ECU coverage that has not been tested.",
        ],
        "open_questions": [
            "Which exact software version and licence applies?",
            "Does it read a known EDC15/EDC16 ECU, and what file size/checksum comes back?",
            "Is a bench Boot-mode test possible, and on which sacrificial ECU?",
            "Chip marking - genuine FT232R or clone?",
            "Measured cable length, shell colour, photos.",
            "Unit cost, MOQ, units on hand, retail price.",
        ],
        "sources": [
            ("FT232R datasheet (FTDI, v2.07)", "https://cdn-shop.adafruit.com/datasheets/DS_FT232R.pdf"),
            ("Galletto 1260 ECU list (obd247)", "https://obd247.com/products/galletto-1260-obd2-eobd-ecu-chip-tuning-scanner-remap-flasher-programmer-tool"),
            ("Galletto 1260 pinout discussion", "https://binunlock.com/t/galletto-1260-cable-pinout.1755"),
            ("EPA tampering / defeat devices", "https://www.epa.gov/enforcement/tampering-and-aftermarket-defeat-devices"),
        ],
    },

    # --------------------------------------------------------------- VAG CAN PRO
    "vag-can-pro": {
        "tagline": "VAG-group diagnostics across K-line, CAN TP2.0 and UDS in one interface.",
        "at_a_glance": [
            ("Role", "USB diagnostic interface for VW/Audi/Seat/Skoda (VCP VAG CAN PRO 5.5.1 type)"),
            ("USB chip", "FTDI FT245R USB FIFO + on-board protocol microcontroller"),
            ("USB ID", "0403:6001, name \"FT245R USB FIFO\", serial A90QMD53, COM5"),
            ("Vehicle side", "OBD-II / SAE J1962 16-pin male"),
            ("Protocols", "CAN TP2.0, UDS (ISO 14229), KWP2000, K-line (ISO 9141)"),
            ("Software", "VAG CAN PRO 5.5.1 (third-party; some kits need a USB licence dongle)"),
            ("Coverage", "VAG roughly 1996 to mid-2010s, including early MQB"),
            ("Status", "Draft - identity checked, no car test, no price"),
        ],
        "identity": [
            ("Product ID", "vag-can-pro"),
            ("SKU", "OBD-VCP551-245"),
            ("Folder", "vag-can-pro/"),
            ("Shell", "Moulded OBD plug with electronics in the shell; exact colour not recorded"),
            ("USB descriptor", "FT245R USB FIFO, VID:PID 0403:6001"),
            ("First-unit serial", "A90QMD53"),
            ("First-unit COM port", "COM5 (Windows 11)"),
            ("Driver seen", "FTDI, installed automatically, status OK"),
            ("Measured length", "Not measured"),
            ("Units on hand", "Not recorded"),
        ],
        "hardware": [
            "The FT245R is a USB-to-parallel FIFO bridge, not a UART: 8 data lines plus RD#/WR#/TXE#/RXF# "
            "handshake, up to 1 Mbyte/s with the D2XX driver (about 300 kB/s with VCP), 128-byte receive and "
            "256-byte transmit buffers.",
            "That FIFO feeds a microcontroller that implements the actual vehicle protocols. This is why the "
            "interface can do CAN TP2.0 and UDS while a KKL cable cannot: the protocol timing is in the "
            "on-board firmware, not in a PC serial driver.",
            "The FT245R also has an FTDIChip-ID security-dongle feature. Some VCP kits use a separate USB "
            "licence dongle instead; whether this unit needs one is not yet confirmed.",
            "Because the microcontroller does the work, the PC sees a serial port but the data is not "
            "human-readable OBD text - only VCP software (or compatible tools) can drive it.",
        ],
        "protocols": [
            ("CAN TP2.0 (ISO 15765-2 transport)", "VAG's CAN transport for older CAN modules; used on A4 B7, "
                                                    "A6 4F, A8 4E, Q7 and others."),
            ("UDS (ISO 14229)", "The newer diagnostic protocol on B8/A5/Q5, Golf VI/VII, Octavia II/III and "
                                 "other MQB-era modules."),
            ("KWP2000", "Older VAG modules over K-line or CAN."),
            ("K-line / KWP1281 (ISO 9141 physical)", "1990s and early-2000s VAG modules, including the "
                                                      "non-CAN part of B7 A4 diagnostics."),
        ],
        "coverage": [
            "VW/Audi/Seat/Skoda roughly 1990/1996 to mid-2010s. Published VCP lists include Audi A2/A3 8P/A4 "
            "B7 8E/A4 B8 8K/A5/A6 4F/A8 4E/Q3/Q5/Q7/TT 8J, Golf III-VII, Passat B5/B6, Bora, Polo, Touran, "
            "T5, New Beetle, Octavia II/III and SEAT Ibiza/Cordero/Leon generations.",
            "Some listings also mention Mercedes Sprinter (VW Crafter) engine/immobiliser only.",
            "Limits: newest MQB/MLB-Evo and gateway-protected models may need newer software; the module list "
            "depends on the VCP version and the car's gateway.",
            "Not for non-VAG makes (except the Crafter/Sprinter note), not for ELM327 apps, not for VCDS or ODIS.",
        ],
        "software": [
            ("VAG CAN PRO 5.5.1", "The matching third-party suite. Run as administrator. Reported to prefer "
                                   "Windows XP/7; some builds work on 32/64-bit Windows 10, but Windows 11 is "
                                   "not officially supported - a VM is the safe route."),
            ("Licence dongle", "Some kits ship with a USB dongle; without it the software may run in demo mode. "
                               "Confirm what this unit needs before selling."),
            ("VCP driver folder", "If Device Manager shows FT245R USB FIFO with a warning, point the driver "
                                   "update at the driver folder that comes with the software."),
            ("Not VCDS / ODIS", "The hardware is not a Ross-Tech or factory interface and will not work with "
                                 "those programs."),
        ],
        "setup": [
            "Install VCP 5.5.1 (for example to C:\\vcp6) and its driver folder.",
            "Plug in the interface; check Device Manager for FT245R USB FIFO / USB Serial Port (COMx).",
            "Plug in the licence dongle if the kit has one.",
            "Connect to the car's OBD port, ignition ON, engine off.",
            "Run vagcanpro.exe as administrator and let it detect the interface.",
            "Select the control module, read and save the original coding before changing anything.",
        ],
        "tests": [
            ("USB identity", "PASS on first unit - FT245R USB FIFO, 0403:6001, serial A90QMD53, COM5, driver OK."),
            ("Software start", "NOT RUN - needs the VCP install and licence/dongle check."),
            ("K-line module read", "NOT RUN - read one module on a known K-line car."),
            ("CAN TP2.0 read", "NOT RUN - read one module on a known CAN car."),
            ("UDS read", "NOT RUN - read one module on a known UDS car."),
            ("Coding backup", "NOT RUN - read and save coding before any write test."),
            ("Visual", "No photos yet."),
        ],
        "packaging": [
            "Padded box; include the interface, any dongle, and a software/driver card.",
            "State clearly which software version the unit is sold for, and whether a dongle is included.",
            "Add a \"save the original coding first\" card and the Windows-version caveat.",
            "Do not ship a download link for third-party software unless its licence allows it.",
        ],
        "sourcing": [
            "Higher unit cost than the KKL/Galletto cables; the value is the microcontroller firmware and the "
            "VCP software compatibility.",
            "Confirm whether the kit includes the USB dongle - that changes both cost and the listing.",
            "AliExpress listings put VCP 5.5.1 kits around $100-200 (Nov 2026); suggested $44.99 assumes a "
            "cable-only kit and must be re-checked against the actual unit cost.",
            "Ask the supplier for the firmware version and the supported-car list that matches this batch.",
        ],
        "compliance": [
            "\"VAG CAN PRO\", \"VCP\", \"VCDS\" and \"ODIS\" are third-party marks; describe compatibility, "
            "do not rebrand.",
            "Coding and adaptation changes can alter how the car behaves (lighting, comfort, safety systems). "
            "The listing must tell buyers to save original coding and to keep changes road-legal.",
            "Emissions-related coding/flash changes fall under tampering law; do not market emissions delete.",
            "Software licensing: the VCP suite is third-party; do not redistribute it without permission.",
        ],
        "open_questions": [
            "Does this unit include a licence dongle, and does the software run without it?",
            "Exact firmware/protocol version of the on-board microcontroller.",
            "Does it read a K-line module, a CAN TP2.0 module and a UDS module? Which cars?",
            "Windows version that actually works (XP/7 VM vs Windows 10/11).",
            "Measured cable length, shell colour, photos.",
            "Unit cost, MOQ, units on hand, retail price.",
        ],
        "sources": [
            ("FT245R datasheet (FTDI, v2.15)", "https://ftdichip.com/wp-content/uploads/2020/08/DS_FT245R.pdf"),
            ("VCP VAG CAN PRO product page (VXDAS)", "https://www.vxdas.com/products/vcp-vag-can-pro"),
            ("VCP supported-car list (obd2.market)", "https://obd2.market/product/vag-can-pro"),
        ],
    },
}
