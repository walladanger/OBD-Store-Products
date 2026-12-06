#!/usr/bin/env python3
"""
Build site-export/ for the OBD store from the product folders.

  python tools/build_site_export.py

Reads   <product>/product.json, <product>/photos/*.jpg, catalog.csv, tools/product_details.py
Writes  site-export/products.json      one array, every product (load this on the site)
        site-export/products.csv       same data, one row per product (spreadsheets / DB import)
        site-export/index.html         catalogue page (cards -> product pages)
        site-export/products/<slug>.html  designed product page per item
        site-export/descriptions/<slug>.html
        site-export/store-description.html / .md
        site-export/images/<slug>/<slug>-N.jpg (1600 px) and -N-thumb.jpg (600 px)
        site-export/datasheets/<slug>-datasheet.pdf and a copy in each product folder
        <product>/PRODUCTION.md        verbose production detail sheet
        site-export/preview.html       raw data preview (double-click to see every listing)
Needs   Python 3.8+, Pillow and ReportLab (pip install pillow reportlab)
"""
import csv, html, json, pathlib, re, sys

from PIL import Image, ImageOps

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from product_details import DETAIL

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site-export"
STORE_CURRENCY = "USD"

# Listing content per product. Prices are SUGGESTIONS until price_confirmed is true.
LISTINGS = {
  "kkl-409-clip": {
    "slug": "kkl-409-usb-k-line-cable-ftdi",
    "sku": "OBD-KKL409-FT",
    "title": "KKL 409.1 USB K-Line OBD2 Cable, FTDI FT232R",
    "category": "Diagnostic cables",
    "tags": ["K-line", "KKL", "FTDI", "VW", "Audi", "Seat", "Skoda", "OBD2", "USB"],
    "price": 24.99, "price_confirmed": False,
    "ready": True,
    "short": "USB to OBD-II K-line interface with an FTDI FT232R chip, for VW, Audi, Seat and Skoda with K-line diagnostics (about 1996 to 2005).",
    "intro": "A plain KKL 409.1-style interface: the FTDI chip turns USB into a serial port, and the cable's K-line driver puts that serial data on OBD pin 7. Diagnostic software on your PC does the talking.",
    "features": [
      "FTDI FT232R USB chip: Windows 10 and 11 get the driver from Windows Update",
      "K-line (pin 7) and L-line (pin 15) on the standard 16-pin OBD-II plug",
      "ISO 9141-2, ISO 14230 KWP2000 and VW KW1281 protocols",
      "Works with diagnostic software that supports KKL ('dumb') interfaces",
      "Red status LED",
      "Tested before shipping: USB identity and K-line echo",
    ],
    "specs": {
      "USB chip": "FTDI FT232R (FT232RL / FT232RQ)",
      "USB ID": "0403:6001, USB name \"FT232R USB UART\"",
      "USB serial (first unit)": "AM6KP9MU, REV 0600",
      "Latency timer": "Set to 1 ms for K-line work (stock is 16 ms)",
      "PC connection": "USB-A, appears as a COM port",
      "Vehicle connection": "OBD-II (SAE J1962) 16-pin male",
      "Protocols": "ISO 9141-2, ISO 14230 KWP2000 (K-line), VW KW1281",
      "Power": "12 V from OBD pin 16 (K-line driver); USB powers the chip",
      "Operating system": "Windows 10 / 11 (FTDI drivers also exist for macOS and Linux)",
      "Housing": "Translucent red, snap-fit",
    },
    "works_with": ["VW, Audi, Seat and Skoda with K-line diagnostics, roughly model years 1996 to 2005",
                   "Other 1996 to 2007 OBD-II cars that use K-line (ISO 9141-2 / KWP2000), with suitable software"],
    "not_for": ["CAN-bus cars: most VW and Audi from 2005, and every US-market car from 2008",
                "ELM327 phone apps (Torque, Car Scanner and similar)",
                "J1850 PWM / VPW (older Ford and GM)"],
    "requirements": ["Windows 10 or 11 PC with a USB-A port", "K-line diagnostic software that supports KKL interfaces"],
    "setup": ["Plug the cable into the PC. Windows installs the FTDI driver (if not: Device Manager > FT232R USB UART > Update driver > Search automatically).",
              "In Device Manager > Ports, note the COM number (for example COM3).",
              "Select that COM port in your diagnostic software.",
              "Plug the cable into the car's OBD-II port and switch the ignition on."],
    "in_box": ["1 x KKL 409.1 USB to OBD-II cable"],
    "faq": [
      ["Will it work on my car?", "Only if the car uses K-line diagnostics. Most VW-group cars up to about 2005 do; CAN-bus cars (most 2005 and later, all US cars from 2008) do not."],
      ["Does it work with phone apps?", "No. It is a USB cable for PC software; phone apps expect an ELM327 adapter."],
      ["Which driver do I need?", "The FTDI driver. Windows 10 and 11 fetch it from Windows Update (Device Manager > Update driver > Search automatically if it does not install itself). The cable then appears under Ports as USB Serial Port (COMx)."],
    ],
  },
  "kkl-409-screw": {
    "slug": "kkl-409-usb-k-line-cable-led",
    "sku": "OBD-KKL409-LED",
    "title": "KKL 409.1 USB K-Line OBD2 Cable with LED",
    "category": "Diagnostic cables",
    "tags": ["K-line", "KKL", "VW", "Audi", "Seat", "Skoda", "OBD2", "USB"],
    "price": 19.99, "price_confirmed": False,
    "ready": False,  # USB chip not identified yet
    "short": "USB to OBD-II K-line interface in a screw-assembled shell with a red status LED, for VW, Audi, Seat and Skoda with K-line diagnostics (about 1996 to 2005).",
    "intro": "A KKL 409.1-style interface: a USB-serial chip plus a K-line driver on OBD pin 7. Diagnostic software on your PC does the talking.",
    "features": [
      "K-line (pin 7) and L-line (pin 15) on the standard 16-pin OBD-II plug",
      "ISO 9141-2, ISO 14230 KWP2000 and VW KW1281 protocols",
      "Works with diagnostic software that supports KKL ('dumb') interfaces",
      "Screw-assembled shell with red status LED",
      "Tested before shipping: USB identity and K-line echo",
    ],
    "specs": {
      "USB chip": "FTDI FT232R (stated for the model; confirm with Identify-Cable.bat)",
      "USB ID": "0403:6001 (stated; confirm with Identify-Cable.bat)",
      "USB serial (first unit)": "From the first unit report",
      "PC connection": "USB-A, appears as a COM port",
      "Vehicle connection": "OBD-II (SAE J1962) 16-pin male",
      "Protocols": "ISO 9141-2, ISO 14230 KWP2000 (K-line), VW KW1281",
      "Power": "12 V from OBD pin 16 (K-line driver); USB powers the chip",
      "Operating system": "Windows 10 / 11",
      "Housing": "Translucent red, 4 screws, red LED",
    },
    "works_with": ["VW, Audi, Seat and Skoda with K-line diagnostics, roughly model years 1996 to 2005",
                   "Other 1996 to 2007 OBD-II cars that use K-line (ISO 9141-2 / KWP2000), with suitable software"],
    "not_for": ["CAN-bus cars: most VW and Audi from 2005, and every US-market car from 2008",
                "ELM327 phone apps", "J1850 PWM / VPW (older Ford and GM)"],
    "requirements": ["Windows 10 or 11 PC with a USB-A port", "K-line diagnostic software that supports KKL interfaces"],
    "setup": ["Plug the cable into the PC and let Windows install the USB-serial driver.",
              "In Device Manager > Ports, note the COM number.",
              "Select that COM port in your diagnostic software.",
              "Plug the cable into the car's OBD-II port and switch the ignition on."],
    "in_box": ["1 x KKL 409.1 USB to OBD-II cable"],
    "faq": [
      ["Will it work on my car?", "Only if the car uses K-line diagnostics. Most VW-group cars up to about 2005 do; CAN-bus cars do not."],
      ["Does it work with phone apps?", "No. It is a USB cable for PC software."],
    ],
  },
  "galletto-1260": {
    "slug": "galletto-1260-eobd2-ecu-read-write-cable",
    "sku": "OBD-GAL1260-FT",
    "title": "Galletto 1260 (EOBD2) USB ECU Read/Write Cable, FTDI FT232R",
    "category": "ECU programming cables",
    "tags": ["ECU", "K-line", "EOBD2", "Galletto", "FTDI", "EDC15", "EDC16", "ME7"],
    "price": 29.99, "price_confirmed": False,
    "ready": False,  # needs photos and a decision on software
    "short": "USB to OBD-II K-line cable for reading, backing up and writing the flash memory of supported older ECUs (Bosch EDC15 / EDC16 / ME7, Siemens, Marelli, Delphi).",
    "intro": "The Galletto 1260 is an EOBD2-type K-line interface for ECU flash read and write on supported pre-2008 ECUs. It is not a scan tool: it does not read fault codes or live data.",
    "features": [
      "FTDI FT232R chip with the \"EOBD2\" USB name that EOBD2-type flashing software looks for",
      "Reads and writes ECU flash over K-line (OBD pin 7)",
      "Bosch EDC15 / EDC16 (older software), ME7.x, M2.1, M5.2; Siemens MS4x / MSS5x / SID; Marelli IAW; Delphi DDCR",
      "Read and keep a backup of the original before any write",
      "Tested before shipping: USB identity",
    ],
    "specs": {
      "USB chip": "FTDI FT232R",
      "USB ID": "0403:6001, USB name \"EOBD2\"",
      "USB serial (first unit)": "47514789",
      "PC connection": "USB-A, appears as a COM port (keep it below COM10)",
      "Vehicle connection": "OBD-II (SAE J1962) 16-pin male",
      "Protocol": "K-line ECU flash access",
      "Operating system": "Windows",
    },
    "works_with": ["Supported Bosch, Siemens, Marelli and Delphi ECUs, mostly 1998 to 2007 (VW-group 1.9 TDI PD and 1.8T, BMW E36 / E46 / E39 / E53, PSA HDi, Fiat / Alfa JTD and similar)"],
    "not_for": ["CAN-only, protected ECUs (Bosch MED17 / EDC17, Simos 8 and later), which covers most cars from about 2008",
                "Fault codes, live data, coding or adaptations", "ELM327 apps"],
    "requirements": ["Windows PC with a USB-A port", "ECU flashing software that supports EOBD2-type interfaces", "Battery charger or stable 12 V supply on the car"],
    "setup": ["Plug the cable into the PC and let Windows install the FTDI driver.",
              "In Device Manager > Ports, check the COM number; keep it below COM10 (Port Settings > Advanced).",
              "Connect a battery charger to the car, plug the cable into the OBD-II port and switch the ignition on.",
              "In the flashing software, pick the ECU type and READ first. Save the original file before any write."],
    "in_box": ["1 x Galletto 1260 (EOBD2) USB to OBD-II cable"],
    "faq": [
      ["Is software included?", "Hardware only. It works with ECU flashing software that supports EOBD2-type interfaces."],
      ["Does it work on newer cars?", "No. CAN-only protected ECUs (most cars from about 2008) are not supported."],
      ["Anything to know before writing?", "Use a battery charger, keep the PC awake, and always read and save the original file first."],
    ],
  },
  "vag-can-pro": {
    "slug": "vag-can-pro-compatible-usb-interface",
    "sku": "OBD-VCP551-245",
    "title": "VAG CAN PRO 5.5.1-Compatible USB Diagnostic Interface (CAN, UDS, K-line)",
    "category": "Diagnostic cables",
    "tags": ["VAG", "CAN", "UDS", "TP2.0", "K-line", "VW", "Audi", "Seat", "Skoda", "FTDI"],
    "price": 44.99, "price_confirmed": False,
    "ready": False,  # needs photos and a decision on software / dongle
    "short": "USB diagnostic interface for VW, Audi, Seat and Skoda covering CAN TP2.0, UDS and K-line, for use with VAG CAN PRO 5.5.1 software.",
    "intro": "An FTDI FT245R USB link feeds an on-board microcontroller that handles CAN TP2.0, UDS and K-line, so it reaches both older K-line cars and CAN-based VW-group models.",
    "features": [
      "CAN TP2.0, UDS (ISO 14229), KWP2000 and K-line (ISO 9141) protocols",
      "Fault codes, live data, coding, adaptations and basic settings with VAG CAN PRO 5.5.1 software",
      "FTDI FT245R USB link to an on-board protocol microcontroller",
      "Covers K-line VW-group cars through CAN and UDS models (roughly 1996 to the mid 2010s)",
      "Tested before shipping: USB identity",
    ],
    "specs": {
      "USB chip": "FTDI FT245R (USB FIFO) + protocol microcontroller",
      "USB ID": "0403:6001, USB name \"FT245R USB FIFO\"",
      "USB serial (first unit)": "A90QMD53",
      "PC connection": "USB-A",
      "Vehicle connection": "OBD-II (SAE J1962) 16-pin male",
      "Protocols": "CAN TP2.0, UDS (ISO 14229), KWP2000, K-line (ISO 9141)",
      "Software version": "VAG CAN PRO 5.5.1",
      "Operating system": "Windows",
    },
    "works_with": ["VW, Audi, Seat and Skoda from K-line models through CAN and UDS models (roughly 1996 to the mid 2010s)"],
    "not_for": ["Non-VW-group makes", "ELM327 apps", "VCDS or ODIS", "Some of the newest MQB / MLB-Evo and gateway-protected models"],
    "requirements": ["Windows PC with a USB-A port", "VAG CAN PRO 5.5.1 software (licensed separately)"],
    "setup": ["Install the VAG CAN PRO software and its driver.",
              "Plug the interface into the PC; it appears in Device Manager as an FTDI device.",
              "Plug it into the car's OBD-II port and switch the ignition on (engine off).",
              "Run the software, let it find the interface, then pick a control module. Save the original coding before changing anything."],
    "in_box": ["1 x VAG CAN PRO 5.5.1-compatible USB to OBD-II interface"],
    "faq": [
      ["Is this the original VCP from Vag-Tech?", "No. It is a compatible interface; see the software note for what is included."],
      ["Does it work with ELM327 apps or VCDS?", "No. It needs VAG CAN PRO software."],
    ],
  },
}

WARN = "Diagnostics and ECU work change how a car behaves. Keep battery voltage stable (use a charger for long sessions) and save original values or files before changing anything."

# catalog.csv is the single source of truth for stock status: id, chip, USB ID,
# units tested, status and price. Filled by load_catalog() in main().
CATALOG = {}


def load_catalog():
    rows = []
    path = ROOT / "catalog.csv"
    if path.exists():
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    for r in rows:
        CATALOG[r["id"]] = r
    return rows


def _units(r):
    try:
        return int((r.get("units_tested") or "0").strip() or 0)
    except ValueError:
        return 0


def _price_text(r):
    p = (r.get("price_usd") or "").strip()
    return f"{STORE_CURRENCY} {float(p):.2f}" if p else "not set"


def status_note(pid):
    """One-line honesty note for a draft listing, taken from catalog.csv."""
    r = CATALOG.get(pid)
    if not r or r.get("status") != "draft":
        return ""
    units = _units(r)
    return (f"Draft: {units} unit{'s' if units != 1 else ''} tested and no price set. "
            "This listing is not ready to publish until a unit passes its test and a price is confirmed.")


def store_description_html(rows):
    n = len(rows)
    drafts = sum(1 for r in rows if r.get("status") == "draft")
    tested = sum(_units(r) for r in rows)
    priced = sum(1 for r in rows if (r.get("price_usd") or "").strip())
    lines = ("<li><code>kkl-409-clip</code> and <code>kkl-409-screw</code>: "
             "K-line KKL 409.1, FT232R, <code>0403:6001</code></li>")
    lines += "".join(
        f"<li><code>{html.escape(r['id'])}</code> &mdash; {html.escape(r['name'])}: "
        f"{html.escape(r['chip'])}, <code>{html.escape(r['vid_pid'])}</code> &mdash; "
        f"{html.escape(r['protocols'])}</li>"
        for r in rows if r["id"] not in ("kkl-409-clip", "kkl-409-screw"))
    trows = "".join(
        "<tr>"
        f"<td><code>{html.escape(r['id'])}</code><br>{html.escape(r['name'])}</td>"
        f"<td>{html.escape(r['chip'])}</td>"
        f"<td><code>{html.escape(r['vid_pid'])}</code></td>"
        f"<td>{html.escape(r['protocols'])}</td>"
        f"<td>{html.escape(r['units_tested'] or '0')}</td>"
        f"<td>{html.escape(_price_text(r))}</td>"
        f"<td><code>{html.escape(r['status'])}</code></td>"
        f"<td><a href=\"../{html.escape(r['sheet'])}\">{html.escape(r['sheet'])}</a></td>"
        "</tr>" for r in rows)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>OBD Store - what we sell and where each product stands</title>
<style>
body{{font:16px/1.6 system-ui,Segoe UI,sans-serif;margin:0;background:#f4f5f7;color:#16181d}}
main{{max-width:900px;margin:0 auto;padding:32px 20px 64px;background:#fff}}
h1{{font-size:28px;margin:0 0 6px}}h2{{font-size:19px;margin:28px 0 8px}}
.lead{{font-size:18px;color:#3d4350;margin:0 0 18px}}
table{{border-collapse:collapse;width:100%;font-size:13.5px;margin-top:8px}}
th,td{{text-align:left;padding:7px 9px;border-bottom:1px solid #e4e7ec;vertical-align:top}}
th{{background:#f7f8fa;color:#5b6270;font-weight:600}}
blockquote{{margin:18px 0;padding:12px 16px;background:#fff8e6;border-left:4px solid #e0a800;color:#3d3220}}
code{{font-size:.92em;background:#f2f4f7;padding:1px 4px;border-radius:4px}}
.draft{{color:#8a5a00;font-weight:600}}.ok{{color:#126b2f;font-weight:600}}
ul{{padding-left:22px}}li{{margin:2px 0}}
</style></head><body><main>
<h1>OBD Store - product catalogue</h1>
<p class="lead">{n} products in the catalogue. {drafts} are drafts, {tested} units have been tested in total,
and {priced} of {n} have a confirmed price.</p>

<h2>The catalogue as it stands</h2>
<blockquote>
<p><code>catalog.csv</code> lists {n} products, {'all draft' if drafts == n else f'{drafts} draft'}, none with a unit tested or a price:</p>
<ul>{lines}</ul>
</blockquote>

<h2>Every product</h2>
<table>
<thead><tr><th>Product</th><th>Chip</th><th>USB ID</th><th>Protocols / role</th><th>Units tested</th><th>Price</th><th>Status</th><th>Sheet</th></tr></thead>
<tbody>{trows}</tbody>
</table>

<h2>What "draft" means here</h2>
<p>A draft is a real cable with a known identity, not a promise. The USB chip, USB ID and first-unit
serial are recorded in <code>catalog.csv</code>. What is still missing is a filed unit report: the
K-line echo test (or a car test for the CAN/UDS interface) has not been run and passed, so the
catalogue shows <code>units_tested = 0</code> and no price.</p>
<p>Each product becomes <span class="ok">ready</span> only when its folder holds a passing report in
<code>units/</code>, its photos and measured cable length are in, and a price is confirmed. Nothing
is published before that.</p>

<h2>What each product is for</h2>
<ul>
<li><strong>KKL 409.1 (clip and screw shells)</strong> - K-line diagnostic passthrough for VW, Audi,
Seat and Skoda with K-line diagnostics, roughly 1996-2005, plus other K-line OBD-II cars of that era.
Not for CAN cars, not for ELM327 apps.</li>
<li><strong>EOBD2 Galletto 1260</strong> - K-line ECU flash read/write for supported Bosch, Siemens,
Marelli and Delphi ECUs, roughly 1998-2007. Not a scan tool.</li>
<li><strong>VCP VAG CAN PRO V5.5.1</strong> - VAG-group diagnostic interface covering CAN TP2.0, UDS
and K-line, roughly 1996 to the mid 2010s. Needs the VCP software.</li>
</ul>

<p><em>{html.escape(WARN)}</em></p>
</main></body></html>
"""


def store_description_md(rows):
    n = len(rows)
    drafts = sum(1 for r in rows if r.get("status") == "draft")
    tested = sum(_units(r) for r in rows)
    lines = "- `kkl-409-clip` and `kkl-409-screw`: K-line KKL 409.1, FT232R, `0403:6001`"
    lines += "\n" + "\n".join(
        f"- `{r['id']}` — {r['name']}: {r['chip']}, `{r['vid_pid']}` — {r['protocols']}"
        for r in rows if r["id"] not in ("kkl-409-clip", "kkl-409-screw"))
    table = "\n".join(
        f"| `{r['id']}` | {r['name']} | {r['chip']} | `{r['vid_pid']}` | {r['units_tested'] or '0'} | {_price_text(r)} | {r['status']} | `{r['sheet']}` |"
        for r in rows)
    return f"""# OBD Store - product catalogue

{n} products in the catalogue. {drafts} are drafts, {tested} units have been tested in total.

## The catalogue as it stands

`catalog.csv` lists {n} products, {'all draft' if drafts == n else f'{drafts} draft'}, none with a unit tested or a price:

{lines}

## Every product

| Product | Name | Chip | USB ID | Units tested | Price | Status | Sheet |
| --- | --- | --- | --- | --- | --- | --- | --- |
{table}

## What "draft" means here

A draft is a real cable with a known identity, not a promise. The USB chip, USB ID and first-unit
serial are recorded in `catalog.csv`. What is still missing is a filed unit report: the K-line echo
test (or a car test for the CAN/UDS interface) has not been run and passed, so the catalogue shows
`units_tested = 0` and no price.

A product becomes **ready** only when its folder holds a passing report in `units/`, its photos and
measured cable length are in, and a price is confirmed. Nothing is published before that.

*{WARN}*
"""


def li(items):
    return "".join(f"<li>{html.escape(x)}</li>" for x in items)


def description_html(L, pid=None):
    specs = "".join(f"<tr><th>{html.escape(k)}</th><td>{html.escape(v)}</td></tr>" for k, v in L["specs"].items())
    faq = "".join(f"<h4>{html.escape(q)}</h4><p>{html.escape(a)}</p>" for q, a in L["faq"])
    note = status_note(pid) if pid else ""
    status = f"<p><strong>Draft.</strong>{html.escape(note[len('Draft:'):])}</p>" if note else ""
    return (f"{status}<p>{html.escape(L['intro'])}</p>"
            f"<h3>Features</h3><ul>{li(L['features'])}</ul>"
            f"<h3>Works with</h3><ul>{li(L['works_with'])}</ul>"
            f"<h3>Not for</h3><ul>{li(L['not_for'])}</ul>"
            f"<h3>Specifications</h3><table>{specs}</table>"
            f"<h3>In the box</h3><ul>{li(L['in_box'])}</ul>"
            f"<h3>FAQ</h3>{faq}"
            f"<p><em>{html.escape(WARN)}</em></p>")


def export_images(pid, slug):
    src = sorted((ROOT / pid / "photos").glob("*.jpg"))
    src = [p for p in src if "ASSUMED" not in p.name]  # unconfirmed photos stay out
    # label close-ups first, then the rest
    src.sort(key=lambda p: (0 if "label" in p.name else 1, p.name))
    out = []
    d = OUT / "images" / slug
    d.mkdir(parents=True, exist_ok=True)
    for n, p in enumerate(src, 1):
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        big = im.copy(); big.thumbnail((1600, 1600))
        th = im.copy(); th.thumbnail((600, 600))
        bn, tn = f"{slug}-{n}.jpg", f"{slug}-{n}-thumb.jpg"
        big.save(d / bn, "JPEG", quality=85, optimize=True, progressive=True)
        th.save(d / tn, "JPEG", quality=82, optimize=True, progressive=True)
        out.append({"src": f"images/{slug}/{bn}", "thumb": f"images/{slug}/{tn}",
                    "width": big.width, "height": big.height,
                    "alt": f"{LISTINGS[pid]['title']} - photo {n}", "source_file": f"{pid}/photos/{p.name}"})
    return out


PREVIEW = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>OBD Store - product preview</title>
<style>
body{font:15px/1.5 system-ui,Segoe UI,sans-serif;margin:0;background:#f4f5f7;color:#16181d}
header{padding:20px 28px;background:#fff;border-bottom:1px solid #e2e4e9}h1{margin:0;font-size:20px}
header p{margin:4px 0 0;color:#5b6270}main{max-width:1100px;margin:24px auto;padding:0 20px;display:grid;gap:24px}
article{background:#fff;border:1px solid #e2e4e9;border-radius:10px;padding:22px;display:grid;grid-template-columns:340px 1fr;gap:24px}
@media(max-width:800px){article{grid-template-columns:1fr}}
.gal img.main{width:100%;aspect-ratio:1;object-fit:cover;border-radius:8px;background:#eceef2}
.thumbs{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.thumbs img{width:60px;height:60px;object-fit:cover;border-radius:6px;cursor:pointer;border:2px solid transparent}
.thumbs img:hover{border-color:#0b5cb8}.nophoto{aspect-ratio:1;display:grid;place-items:center;border:2px dashed #c9cdd6;border-radius:8px;color:#7a8190}
h2{margin:0 0 4px;font-size:19px}.price{font-size:20px;font-weight:600}.sku{color:#7a8190;font-size:13px}
.badge{display:inline-block;padding:2px 8px;border-radius:99px;font-size:12px;font-weight:600;margin-right:6px}
.draft{background:#fff3d6;color:#8a5a00}.ready{background:#dcf5e3;color:#126b2f}.missing{color:#8a5a00;font-size:13px}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:5px 8px;border-bottom:1px solid #eceef2;vertical-align:top}th{width:38%;color:#5b6270;font-weight:500}
h3{font-size:15px;margin:16px 0 4px}h4{font-size:14px;margin:10px 0 2px}ul{margin:4px 0;padding-left:20px}
details{margin-top:12px;font-size:13px;color:#5b6270}
</style></head><body>
<header><h1>OBD Store - product preview</h1><p>Rendered from products.json. Drafts are not ready to publish until "missing" is empty.</p></header>
<main id="m"></main>
<script>
const P = __DATA__;
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
document.getElementById("m").innerHTML = P.map(p => `
<article>
  <div class="gal">${p.images.length ? `<img class="main" src="${esc(p.images[0].src)}" alt="${esc(p.images[0].alt)}">
    <div class="thumbs">${p.images.map(i => `<img src="${esc(i.thumb)}" alt="${esc(i.alt)}" onclick="this.closest('.gal').querySelector('.main').src='${esc(i.src)}'">`).join("")}</div>`
    : `<div class="nophoto">No photos yet</div>`}</div>
  <div>
    <span class="badge ${p.status}">${p.status}</span>${p.missing.length ? `<span class="missing">missing: ${esc(p.missing.join(", "))}</span>` : ""}
    <h2>${esc(p.title)}</h2>
    <div class="price">$${Number(p.price).toFixed(2)} ${p.price_confirmed ? "" : "<span class='missing'>(suggested)</span>"}</div>
    <div class="sku">SKU ${esc(p.sku)} &middot; ${esc(p.category)}</div>
    <p>${esc(p.short_description)}</p>
    ${p.description_html}
    <details><summary>Internal notes (not for the site)</summary><ul>${p.internal.selling_notes.map(n => `<li>${esc(n)}</li>`).join("") || "<li>none</li>"}</ul></details>
  </div>
</article>`).join("");
</script></body></html>
"""


def write_preview(products):
    data = json.dumps(products).replace("</", "<\\/")
    (OUT / "preview.html").write_text(PREVIEW.replace("__DATA__", data), encoding="utf-8")


# ---------------------------------------------------------------- data sheets
REV_DATE = __import__("datetime").date.today().isoformat()

def _latin(t):
    t = str(t)
    for a, b in {"→": "->", "–": "-", "—": "-", "‘": "'", "’": "'",
                 "“": '"', "”": '"', "…": "...", " ": " "}.items():
        t = t.replace(a, b)
    return t.encode("latin-1", "replace").decode("latin-1")


def write_datasheet(p, pdf_path):
    """Designed one-page product sheet (Letter) - the same content as the HTML page."""
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.pdfbase.pdfmetrics import stringWidth
    from reportlab.platypus import (Image as RLImage, KeepTogether, ListFlowable, ListItem,
                                    Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)
    from xml.sax.saxutils import escape

    D = DETAIL.get(p["id"], {})
    INK, MUTED, RULE, SOFT, ACCENT, DRAFT, OK = (
        colors.HexColor(c) for c in
        ("#14171C", "#5B6270", "#DDE1E7", "#F4F5F7", "#8E1B1B", "#B45309", "#15803D"))
    base = ParagraphStyle("b", fontName="Helvetica", fontSize=7.05, leading=8.9, textColor=INK)
    tiny = ParagraphStyle("t", parent=base, fontSize=6.35, leading=7.9, textColor=MUTED)
    lead = ParagraphStyle("l", parent=base, fontSize=8.0, leading=10.4)
    h = ParagraphStyle("h", parent=base, fontName="Helvetica-Bold", fontSize=7.2, leading=9,
                       textColor=ACCENT, spaceBefore=0, spaceAfter=3)
    cellk = ParagraphStyle("k", parent=base, fontSize=6.7, leading=8.5, textColor=MUTED)
    cellv = ParagraphStyle("v", parent=base, fontSize=6.7, leading=8.5)
    E = lambda t: escape(_latin(t))

    def H(t):
        return Paragraph(E(t).upper(), h)

    def kv(rows, kw):
        t = Table([[Paragraph(E(k), cellk), Paragraph(E(v), cellv)] for k, v in rows],
                  colWidths=[kw * 0.34, kw * 0.66])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
            ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
        return t

    def bullets(items, numbered=False, style=base):
        """Bullet/numbered paragraphs that wrap to the cell width (ListFlowable does not)."""
        out = []
        for n, item in enumerate(items, 1):
            out.append(Paragraph(E(item), ParagraphStyle(
                f"b{n}", parent=style, leftIndent=11, bulletIndent=0),
                bulletText=f"{n}." if numbered else "\u2022"))
        return out

    W = letter[0] - 1.0 * inch
    story = []
    draft = p["status"] != "ready"
    story.append(Paragraph(E(D.get("tagline", p["short_description"])), lead))
    story.append(Spacer(1, 7))

    # --- photo | at a glance -------------------------------------------------
    glance = D.get("at_a_glance") or [(k, v) for k, v in p["specs"].items()]
    photo_w = 2.05 * inch
    left = []
    if p["images"]:
        img_path = OUT / p["images"][0]["src"]
        im = Image.open(img_path)
        ih = photo_w * im.height / im.width
        if ih > 2.05 * inch:
            ih = 2.05 * inch
            photo_w = ih * im.width / im.height
        pic = RLImage(str(img_path), width=photo_w, height=ih)
        cap = Paragraph(E("Photo: first unit" + (" (label)" if "label" in p["images"][0]["src"] else "")), tiny)
        left = [[pic], [Spacer(1, 2)], [cap]]
    else:
        box = Table([[Paragraph(E("PHOTO\nTO FOLLOW"), ParagraphStyle(
            "ph", parent=tiny, alignment=1, fontSize=7, leading=9, textColor=MUTED))]],
            colWidths=[photo_w], rowHeights=[1.75 * inch])
        box.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.7, RULE),
                                 ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                                 ("BACKGROUND", (0, 0), (-1, -1), SOFT)]))
        left = [[box]]
    lefttbl = Table(left, colWidths=[photo_w])
    lefttbl.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                                 ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                 ("TOPPADDING", (0, 0), (-1, -1), 0),
                                 ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    glance_w = W - photo_w - 0.22 * inch
    right = [H("At a glance"), kv(glance, glance_w)]
    top = Table([[lefttbl, right]], colWidths=[photo_w + 0.22 * inch, glance_w])
    top.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("RIGHTPADDING", (0, 0), (0, -1), 0.22 * inch),
                             ("RIGHTPADDING", (1, 0), (1, -1), 0),
                             ("TOPPADDING", (0, 0), (-1, -1), 0)]))
    story += [top, Spacer(1, 5)]

    # --- specifications, two columns ----------------------------------------
    specs = list(p["specs"].items())
    half = (len(specs) + 1) // 2
    kw = W / 2 - 8
    spec_row = Table([[kv(specs[:half], kw), kv(specs[half:], kw)]], colWidths=[W / 2, W / 2])
    spec_row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                  ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                  ("RIGHTPADDING", (0, 0), (0, -1), 14),
                                  ("RIGHTPADDING", (1, 0), (1, -1), 0)]))
    story += [H("Specifications"), spec_row, Spacer(1, 5)]

    # --- protocols | coverage ------------------------------------------------
    prot = D.get("protocols", [])
    colw = W * 0.52 - 16
    prot_rows = [[Paragraph(E(k), cellk), Paragraph(E(v), cellv)] for k, v in prot]
    prot_tbl = Table(prot_rows, colWidths=[colw * 0.31, colw * 0.69]) if prot_rows else None
    if prot_tbl:
        prot_tbl.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
            ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
    cov = D.get("coverage", [])[:6]
    two = Table([[[H("Protocols"), prot_tbl or Paragraph("", base)],
                  [H("Coverage")] + bullets(cov)],
                 ], colWidths=[W * 0.52, W * 0.48])
    two.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("RIGHTPADDING", (0, 0), (0, -1), 16),
                             ("RIGHTPADDING", (1, 0), (1, -1), 0)]))
    story += [two, Spacer(1, 5)]

    # --- tests ---------------------------------------------------------------
    tests = D.get("tests", [])
    if tests:
        rows = [[Paragraph("<b>Check</b>", cellk), Paragraph("<b>Result</b>", cellk)]]
        for name, res in tests:
            colour = OK if res.upper().startswith("PASS") else (DRAFT if "NOT" in res.upper() else INK)
            rows.append([Paragraph(E(name), cellk),
                         Paragraph(f'<font color="#{colour.hexval()[2:]}">{E(res)}</font>', cellv)])
        tt = Table(rows, colWidths=[1.55 * inch, W - 1.55 * inch])
        tt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                ("BACKGROUND", (0, 0), (-1, 0), SOFT),
                                ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
                                ("TOPPADDING", (0, 0), (-1, -1), 2.4),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
                                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                                ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
        story += [H("What has been tested on a unit"), tt, Spacer(1, 5)]

    # --- setup | box ---------------------------------------------------------
    left = [H("Setup")] + bullets(D.get("setup", [])[:6], numbered=True)
    right = ([H("In the box")] + bullets(p["in_the_box"]) +
             [Spacer(1, 6), H("You also need")] + bullets(p["requirements"]))
    two = Table([[left, right]], colWidths=[W * 0.56, W * 0.44])
    two.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("RIGHTPADDING", (0, 0), (0, -1), 18),
                             ("RIGHTPADDING", (1, 0), (1, -1), 0)]))
    story += [two, Spacer(1, 5)]

    # --- compliance + footer note -------------------------------------------
    comp = " ".join(D.get("compliance", [])[:2])
    box = Table([[Paragraph(E(comp + " " + p["safety_note"]), tiny)]], colWidths=[W])
    box.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), SOFT),
                             ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                             ("LEFTPADDING", (0, 0), (-1, -1), 7),
                             ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                             ("TOPPADDING", (0, 0), (-1, -1), 5),
                             ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    story.append(KeepTogether([box]))

    def header(c, d):
        c.saveState()
        Wp, Hp = letter
        c.setFillColor(INK)
        c.rect(0, Hp - 1.02 * inch, Wp, 1.02 * inch, stroke=0, fill=1)
        c.setFillColor(colors.HexColor("#9CA3AF"))
        c.setFont("Helvetica-Bold", 6.4)
        c.drawString(0.5 * inch, Hp - 0.28 * inch, "OBD STORE  /  PRODUCT SHEET")
        c.setFillColor(colors.white)
        size = 15.5
        while stringWidth(_latin(p["title"]), "Helvetica-Bold", size) > Wp - 1.0 * inch and size > 9:
            size -= 0.5
        c.setFont("Helvetica-Bold", size)
        c.drawString(0.5 * inch, Hp - 0.55 * inch, _latin(p["title"]))
        c.setFillColor(colors.HexColor("#C7CBD1"))
        c.setFont("Helvetica", 7.4)
        c.drawString(0.5 * inch, Hp - 0.76 * inch,
                     _latin(f"SKU {p['sku']}   |   {p['category']}   |   {REV_DATE}"))
        c.setFont("Helvetica-Bold", 7.4)
        c.setFillColor(DRAFT if draft else OK)
        c.drawRightString(Wp - 0.5 * inch, Hp - 0.76 * inch,
                          "DRAFT - NOT READY TO PUBLISH" if draft else "READY")
        c.restoreState()

    def footer(c, d):
        c.saveState()
        Wp, _ = letter
        c.setStrokeColor(RULE); c.setLineWidth(0.5)
        c.line(0.5 * inch, 0.62 * inch, Wp - 0.5 * inch, 0.62 * inch)
        c.setFont("Helvetica", 6.3); c.setFillColor(MUTED)
        c.drawString(0.5 * inch, 0.46 * inch,
                     _latin(f"{p['title']}  |  SKU {p['sku']}  |  Draft product sheet - facts as recorded, not a tested guarantee."))
        c.drawRightString(Wp - 0.5 * inch, 0.46 * inch, "Page 1 of 1")
        c.restoreState()

    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter, leftMargin=0.5 * inch,
                            rightMargin=0.5 * inch, topMargin=1.13 * inch, bottomMargin=0.72 * inch,
                            title=_latin(p["title"]) + " - Product sheet", subject="OBD store product sheet",
                            author="OBD Store")
    doc.build(story, onFirstPage=header, onLaterPages=header)



def write_datasheets(products):
    import shutil
    d = OUT / "datasheets"; d.mkdir(parents=True, exist_ok=True)
    for p in products:
        pdf = OUT / p["datasheet"]
        write_datasheet(p, pdf)
        shutil.copyfile(pdf, ROOT / p["id"] / f"{p['id']}-datasheet.pdf")


def _status_bits(pid):
    r = CATALOG.get(pid, {})
    units = _units(r)
    price = (r.get("price_usd") or "").strip()
    return {
        "units": units,
        "price": _price_text(r),
        "suggested": (r.get("suggested_price_usd") or "").strip(),
        "status": r.get("status", "draft"),
        "note": status_note(pid),
        "sheet": r.get("sheet") or f"{pid}/SHEET.md",
        "market": r.get("market_reference") or "",
    }


def production_md(pid, L):
    """Verbose production detail sheet, generated from tools/product_details.py."""
    D = DETAIL[pid]
    S = _status_bits(pid)
    out = []
    out.append(f"# {L['title']} - production detail sheet\n")
    out.append(f"**Product ID:** `{pid}` · **SKU:** {L['sku']} · **Status:** {S['status']} · "
               f"**Units tested:** {S['units']} · **Price:** {S['price']}\n")
    out.append(f"**Short sheet:** [`SHEET.md`](SHEET.md) · **Datasheet:** "
               f"[`{pid}-datasheet.pdf`]({pid}-datasheet.pdf) · **Store slug:** `{L['slug']}`\n")
    out.append(f"> {D['tagline']}\n")
    out.append("## At a glance\n")
    out.append("| | |\n| --- | --- |")
    out += [f"| {k} | {v} |" for k, v in D["at_a_glance"]]
    out.append("")
    out.append("## Identity and provenance\n")
    out.append("| Field | Value |\n| --- | --- |")
    out += [f"| {k} | {v} |" for k, v in D["identity"]]
    out.append("")
    out.append("## Hardware notes\n")
    out += [f"- {x}" for x in D["hardware"]]
    out.append("")
    out.append("## Protocols\n")
    out.append("| Protocol | What it is |\n| --- | --- |")
    out += [f"| {k} | {v} |" for k, v in D["protocols"]]
    out.append("")
    out.append("## Coverage\n")
    out += [f"- {x}" for x in D["coverage"]]
    out.append("")
    out.append("## Software and drivers\n")
    out.append("| Item | Note |\n| --- | --- |")
    out += [f"| {k} | {v} |" for k, v in D["software"]]
    out.append("")
    out.append("## Setup procedure\n")
    out += [f"{n}. {x}" for n, x in enumerate(D["setup"], 1)]
    out.append("")
    out.append("## Test status\n")
    out.append("| Check | Result |\n| --- | --- |")
    out += [f"| {k} | {v} |" for k, v in D["tests"]]
    out.append("")
    out.append("## Packaging and labelling\n")
    out += [f"- {x}" for x in D["packaging"]]
    out.append("")
    out.append("## Sourcing and pricing notes\n")
    out += [f"- {x}" for x in D["sourcing"]]
    if S["market"]:
        out.append(f"- Market reference from `catalog.csv`: {S['market']}")
    out.append("")
    out.append("## Compliance and naming\n")
    out += [f"- {x}" for x in D["compliance"]]
    out.append("")
    out.append("## Open questions\n")
    out += [f"- [ ] {x}" for x in D["open_questions"]]
    out.append("")
    out.append("## Sources\n")
    out += [f"- [{t}]({u})" for t, u in D["sources"]]
    out.append("")
    out.append("## Catalog record\n")
    out.append("```csv")
    r = CATALOG.get(pid, {})
    out.append("id,name,chip,vid_pid,units_tested,status,price_usd,suggested_price_usd")
    out.append(",".join([r.get("id", pid), r.get("name", L["title"]), r.get("chip", ""),
                         r.get("vid_pid", ""), r.get("units_tested", "0"),
                         r.get("status", "draft"), r.get("price_usd", ""),
                         r.get("suggested_price_usd", "")]))
    out.append("```\n")
    out.append("*Generated from `tools/product_details.py` and `catalog.csv`. Do not hand-edit; edit the source and rebuild.*\n")
    return "\n".join(out)


PAGE_CSS = """
:root{--ink:#14171c;--muted:#5b6270;--paper:#fbfaf7;--rule:#e3ded4;--soft:#f3f1ec;
--accent:#8e1b1b;--draft:#b45309;--ok:#15803d}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
font:15px/1.62 "Segoe UI",system-ui,-apple-system,sans-serif}
.band{background:linear-gradient(130deg,#14171c 0%,#242a33 62%,#3a2323 100%);color:#fff;
padding:46px 24px 38px}
.wrap{max-width:1040px;margin:0 auto}
.eyebrow{font-size:11px;letter-spacing:.18em;color:#a9b0ba;font-weight:700;text-transform:uppercase}
.band h1{font-size:clamp(26px,4vw,40px);line-height:1.12;margin:12px 0 8px;max-width:20ch;letter-spacing:-.01em}
.band .tag{color:#d7dbe0;max-width:62ch;margin:0 0 18px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);color:#e8eaee;
padding:4px 10px;border-radius:99px;font-size:12px}
.chip.draft{background:#3a2411;border-color:#7a4b15;color:#f3c37a;font-weight:700}
.chip.ok{background:#10301c;border-color:#2c6b42;color:#8fe0ac;font-weight:700}
main.wrap{padding:34px 20px 56px}
.hero{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:34px;align-items:start}
@media(max-width:820px){.hero{grid-template-columns:1fr}}
.gallery .main{width:100%;aspect-ratio:4/3;object-fit:contain;background:#fff;border:1px solid var(--rule);
border-radius:12px;padding:10px}
.thumbs{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.thumbs img{width:64px;height:64px;object-fit:cover;border-radius:8px;border:2px solid transparent;cursor:pointer}
.thumbs img:hover{border-color:var(--accent)}
.nophoto{aspect-ratio:4/3;display:grid;place-items:center;border:1.5px dashed #cfc8ba;border-radius:12px;
color:var(--muted);background:#fff;text-align:center;font-size:13px;padding:24px}
.pricebox{border:1px solid var(--rule);border-radius:12px;background:#fff;padding:16px 18px;margin-bottom:22px}
.pricebox .price{font-size:26px;font-weight:700;letter-spacing:-.01em}
.pricebox .sub{font-size:12.5px;color:var(--muted);margin-top:2px}
.note{margin-top:12px;padding:10px 12px;border-left:3px solid var(--draft);background:#fff8ec;
color:#5b4210;font-size:13px;border-radius:0 6px 6px 0}
h2{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);
margin:38px 0 12px;padding-bottom:7px;border-bottom:1px solid var(--rule)}
h3{font-size:15px;margin:0 0 6px}
.glance{margin:0}
.glance div{display:grid;grid-template-columns:132px 1fr;gap:10px;padding:7px 0;border-bottom:1px solid var(--rule)}
.glance dt{color:var(--muted);font-size:13px}
.glance dd{margin:0;font-size:13.5px}
.specgrid{display:grid;grid-template-columns:1fr 1fr;gap:0 34px}
@media(max-width:760px){.specgrid{grid-template-columns:1fr}}
.specgrid div{display:grid;grid-template-columns:150px 1fr;gap:12px;padding:8px 0;border-bottom:1px solid var(--rule)}
.specgrid .k{color:var(--muted);font-size:13px}
.specgrid .v{font-size:13.5px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:34px}
@media(max-width:760px){.two{grid-template-columns:1fr}}
ul,ol{margin:0;padding-left:20px}li{margin:5px 0}
table.data{border-collapse:collapse;width:100%;font-size:13.5px;background:#fff;
border:1px solid var(--rule);border-radius:10px;overflow:hidden}
table.data th{background:var(--soft);text-align:left;font-size:11.5px;letter-spacing:.08em;
text-transform:uppercase;color:var(--muted);padding:9px 12px}
table.data td{padding:9px 12px;border-top:1px solid var(--rule);vertical-align:top}
.pass{color:var(--ok);font-weight:600}.todo{color:var(--draft);font-weight:600}
.box{background:#fff;border:1px solid var(--rule);border-radius:12px;padding:18px 20px}
.box.warn{background:#fff8ec;border-color:#ead7ae;color:#5b4210;font-size:13px}
.docs{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px}
.docs a{display:inline-block;padding:9px 14px;border:1px solid var(--rule);border-radius:8px;
background:#fff;color:var(--ink);text-decoration:none;font-size:13.5px;font-weight:600}
.docs a:hover{border-color:var(--accent);color:var(--accent)}
footer.site{border-top:1px solid var(--rule);margin-top:46px;padding:18px 0 0;color:var(--muted);font-size:12px}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;margin-top:26px}
@media(max-width:780px){.cards{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid var(--rule);border-radius:14px;overflow:hidden;
display:flex;flex-direction:column}
.card .shot{aspect-ratio:4/3;background:var(--soft);display:grid;place-items:center;overflow:hidden}
.card .shot img{width:100%;height:100%;object-fit:cover}
.card .shot.empty{color:var(--muted);font-size:13px;border-bottom:1px dashed #cfc8ba}
.card .body{padding:18px 20px 20px}
.card h3{font-size:18px;margin:8px 0 6px}
.card p{font-size:13.5px;color:#3d4350;margin:0 0 12px}
.card .meta{font-size:11.5px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
.card a.go{font-size:13px;font-weight:700;color:var(--accent);text-decoration:none}
.price{font-weight:700}
@media print{.band{background:#14171c !important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.docs,footer.site{display:none}main.wrap{padding:18px 0}}
"""


def _test_class(res):
    r = res.upper()
    if r.startswith("PASS"):
        return "pass"
    if "NOT" in r:
        return "todo"
    return ""


def product_page_html(p, L):
    D = DETAIL[p["id"]]
    gal = ""
    if p["images"]:
        first = p["images"][0]
        thumbs = "".join(
            f'<img src="../{html.escape(i["thumb"])}" alt="{html.escape(i["alt"])}" '
            f'onclick="document.getElementById(\'hero\').src=\'../{html.escape(i["src"])}\'">'
            for i in p["images"])
        gal = (f'<img id="hero" class="main" src="../{html.escape(first["src"])}" '
               f'alt="{html.escape(first["alt"])}">'
               f'<div class="thumbs">{thumbs}</div>')
    else:
        gal = ('<div class="nophoto"><div><strong>No photos yet</strong><br>'
               'Photos are added to <code>photos/</code> and the page is rebuilt.</div></div>')
    glance = "".join(f"<div><dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd></div>"
                     for k, v in D["at_a_glance"])
    specs = "".join(f'<div><span class="k">{html.escape(k)}</span><span class="v">{html.escape(v)}</span></div>'
                    for k, v in p["specs"].items())
    prot = "".join(f"<tr><td><strong>{html.escape(k)}</strong></td><td>{html.escape(v)}</td></tr>"
                   for k, v in D["protocols"])
    cov = "".join(f"<li>{html.escape(x)}</li>" for x in D["coverage"])
    soft = "".join(f"<li><strong>{html.escape(k)}</strong> - {html.escape(v)}</li>" for k, v in D["software"])
    setup = "".join(f"<li>{html.escape(x)}</li>" for x in D["setup"])
    tests = "".join(f'<tr><td>{html.escape(k)}</td><td class="{_test_class(v)}">{html.escape(v)}</td></tr>'
                    for k, v in D["tests"])
    pack = "".join(f"<li>{html.escape(x)}</li>" for x in D["packaging"])
    src = "".join(f"<li>{html.escape(x)}</li>" for x in D["sourcing"])
    comp = "".join(f"<li>{html.escape(x)}</li>" for x in D["compliance"])
    openq = "".join(f"<li>{html.escape(x)}</li>" for x in D["open_questions"])
    sources = "".join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(t)}</a></li>'
                      for t, u in D["sources"])
    box = "".join(f"<li>{html.escape(x)}</li>" for x in p["in_the_box"])
    req = "".join(f"<li>{html.escape(x)}</li>" for x in p["requirements"])
    S = _status_bits(p["id"])
    badge = (f'<span class="chip {"draft" if S["status"] != "ready" else "ok"}">'
             f'{html.escape(S["status"]).upper()}</span>')
    price = S["price"]
    price_sub = (f"Suggested {STORE_CURRENCY} {float(S['suggested']):.2f}; not confirmed"
                 if S["suggested"] else "No price set")
    note = f'<div class="note">{html.escape(S["note"])}</div>' if S["note"] else ""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(p['title'])} - OBD Store</title>
<meta name="description" content="{html.escape(p['short_description'])}">
<style>{PAGE_CSS}</style></head><body>
<header class="band"><div class="wrap">
  <div class="eyebrow">OBD Store &middot; product sheet</div>
  <h1>{html.escape(p['title'])}</h1>
  <p class="tag">{html.escape(D['tagline'])}</p>
  <div class="chips"><span class="chip">SKU {html.escape(p['sku'])}</span>{badge}
  <span class="chip">{html.escape(p['category'])}</span>
  <span class="chip">{S['units']} unit{'s' if S['units'] != 1 else ''} tested</span></div>
</div></header>
<main class="wrap">
  <section class="hero">
    <div class="gallery">{gal}</div>
    <aside>
      <div class="pricebox">
        <div class="price">{html.escape(price)}</div>
        <div class="sub">{html.escape(price_sub)}</div>
        {note}
      </div>
      <h2 style="margin-top:0">At a glance</h2>
      <dl class="glance">{glance}</dl>
    </aside>
  </section>

  <h2>Specifications</h2>
  <div class="specgrid">{specs}</div>

  <div class="two">
    <section><h2>Protocols</h2>
      <table class="data"><thead><tr><th>Protocol</th><th>What it is</th></tr></thead>
      <tbody>{prot}</tbody></table></section>
    <section><h2>Coverage</h2><ul>{cov}</ul></section>
  </div>

  <h2>What has been tested on a unit</h2>
  <table class="data"><thead><tr><th>Check</th><th>Result</th></tr></thead><tbody>{tests}</tbody></table>

  <div class="two">
    <section><h2>Software and drivers</h2><ul>{soft}</ul></section>
    <section><h2>Setup</h2><ol>{setup}</ol></section>
  </div>

  <div class="two">
    <section><h2>In the box</h2><ul>{box}</ul>
      <h3 style="margin-top:16px">You also need</h3><ul>{req}</ul></section>
    <section><h2>Packaging and labels</h2><ul>{pack}</ul></section>
  </div>

  <div class="two">
    <section><h2>Production and sourcing</h2><ul>{src}</ul></section>
    <section><h2>Compliance and naming</h2><ul>{comp}</ul></section>
  </div>

  <section><h2>Open questions</h2><ul>{openq}</ul></section>

  <section><h2>Documents and sources</h2>
    <div class="docs">
      <a href="../{html.escape(p['datasheet'])}">Data sheet (PDF)</a>
      <a href="../../{html.escape(S['sheet'])}">Short sheet (MD)</a>
      <a href="../../{html.escape(p['id'])}/PRODUCTION.md">Production detail (MD)</a>
      <a href="../store-description.html">Store catalogue</a>
    </div>
    <ul style="margin-top:14px">{sources}</ul>
  </section>

  <p class="box warn" style="margin-top:28px">{html.escape(p['safety_note'])}</p>
  <footer class="site">OBD Store &middot; {html.escape(p['title'])} &middot; SKU {html.escape(p['sku'])}
  &middot; Facts recorded {html.escape(str(REV_DATE))}. Draft products are not offers for sale.</footer>
</main></body></html>
"""


def index_html(products):
    rows = {r["id"]: r for r in CATALOG.values()}
    cards = []
    for p in products:
        r = rows.get(p["id"], {})
        S = _status_bits(p["id"])
        if p["images"]:
            shot = f'<div class="shot"><img src="{html.escape(p["images"][0]["src"])}" alt="{html.escape(p["title"])}"></div>'
        else:
            shot = '<div class="shot empty">No photos yet</div>'
        cards.append(f"""<article class="card">{shot}<div class="body">
  <div class="meta">{html.escape(p['category'])} &middot; {html.escape(p['sku'])}</div>
  <h3>{html.escape(p['title'])}</h3>
  <p>{html.escape(p['short_description'])}</p>
  <div class="meta" style="margin-bottom:10px">{S['units']} units tested &middot;
  <span class="price">{html.escape(S['price'])}</span> &middot; {html.escape(S['status'])}</div>
  <a class="go" href="products/{html.escape(p['slug'])}.html">Product sheet &rarr;</a>
</div></article>""")
    n = len(products)
    drafts = sum(1 for p in products if p["status"] != "ready")
    tested = sum(_units(rows.get(p["id"], {})) for p in products)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>OBD Store - product catalogue</title>
<style>{PAGE_CSS}</style></head><body>
<header class="band"><div class="wrap">
  <div class="eyebrow">OBD Store &middot; catalogue</div>
  <h1>Diagnostic cables, documented before they are sold.</h1>
  <p class="tag">{n} products in the catalogue. {drafts} are drafts, {tested} units have been tested in total,
  and no price is confirmed yet. Every chip, USB ID and test result on these pages comes from a recorded unit check.</p>
  <div class="chips"><span class="chip">{n} products</span><span class="chip draft">{drafts} draft</span>
  <span class="chip">{tested} units tested</span></div>
</div></header>
<main class="wrap">
  <div class="cards">{''.join(cards)}</div>
  <h2>What "draft" means</h2>
  <div class="box">
    <p style="margin:0 0 8px">A draft is a real cable with a recorded identity, not a promise. The USB chip,
    USB ID and first-unit serial are in <code>catalog.csv</code>. What is still missing is a filed unit
    report: the K-line echo test (or a car test for the CAN/UDS interface) has not been run and passed, so
    the catalogue shows <code>units_tested = 0</code> and no price.</p>
    <p style="margin:0">A product becomes <strong>ready</strong> only when its folder holds a passing report
    in <code>units/</code>, its photos and measured cable length are in, and a price is confirmed.</p>
  </div>
  <div class="docs" style="margin-top:18px">
    <a href="store-description.html">Catalogue status page</a>
    <a href="preview.html">Full preview (all listings)</a>
    <a href="products.json">products.json</a>
    <a href="products.csv">products.csv</a>
  </div>
  <footer class="site">OBD Store &middot; generated by <code>tools/build_site_export.py</code>
  &middot; status from <code>catalog.csv</code>.</footer>
</main></body></html>
"""


def main():
    (OUT / "descriptions").mkdir(parents=True, exist_ok=True)
    (OUT / "products").mkdir(parents=True, exist_ok=True)
    rows = load_catalog()
    (OUT / "store-description.html").write_text(store_description_html(rows), encoding="utf-8")
    (OUT / "store-description.md").write_text(store_description_md(rows), encoding="utf-8")
    products = []
    for pid, L in LISTINGS.items():
        pj = ROOT / pid / "product.json"
        P = json.loads(pj.read_text(encoding="utf-8")) if pj.exists() else {}
        imgs = export_images(pid, L["slug"])
        desc = description_html(L, pid)
        (OUT / "descriptions" / f"{L['slug']}.html").write_text(desc, encoding="utf-8")
        row = CATALOG.get(pid, {})
        missing = []
        if not imgs: missing.append("photos")
        if not L["price_confirmed"]: missing.append("price confirmation")
        if _units(row) == 0: missing.append("unit test")
        if "TO CONFIRM" in json.dumps(L["specs"]): missing.append("chip confirmation")
        products.append({
            "id": pid, "slug": L["slug"], "sku": L["sku"], "title": L["title"],
            "status": "ready" if (L["ready"] and not missing and row.get("status") == "ready") else "draft",
            "status_note": status_note(pid),
            "missing": missing,
            "catalog": {k: row.get(k) for k in (
                "chip", "vid_pid", "usb_product_string", "units_tested", "status",
                "price_usd", "identity_checked", "echo_test", "elm327_test", "notes", "sheet")},
            "sheet": row.get("sheet") or f"{pid}/SHEET.md",
            "category": L["category"], "tags": L["tags"],
            "price": L["price"], "currency": STORE_CURRENCY, "price_confirmed": L["price_confirmed"],
            "compare_at_price": None, "stock": P.get("units_on_hand"),
            "short_description": L["short"], "description_html": desc,
            "features": L["features"], "specs": L["specs"],
            "compatibility": {"works_with": L["works_with"], "not_for": L["not_for"]},
            "in_the_box": L["in_box"], "requirements": L["requirements"], "setup": L["setup"],
            "datasheet": f"datasheets/{L['slug']}-datasheet.pdf", "faq": [{"q": q, "a": a} for q, a in L["faq"]],
            "safety_note": WARN,
            "images": imgs,
            "page": f"products/{L['slug']}.html",
            "production_sheet": f"{pid}/PRODUCTION.md",
            "detail": DETAIL[pid],
            "seo": {"title": L["title"][:60], "description": L["short"][:155]},
            "internal": {"selling_notes": P.get("selling_notes", []), "chip": P.get("chip"),
                         "usb_vid_pid": P.get("usb_vid_pid"), "product_folder": f"{pid}/"},
        })
    for p in products:
        L = LISTINGS[p["id"]]
        (ROOT / p["id"] / "PRODUCTION.md").write_text(production_md(p["id"], L), encoding="utf-8")
        (OUT / "products" / f"{p['slug']}.html").write_text(product_page_html(p, L), encoding="utf-8")
    (OUT / "index.html").write_text(index_html(products), encoding="utf-8")
    (OUT / "products.json").write_text(json.dumps(products, indent=2) + "\n", encoding="utf-8")
    cols = ["id", "slug", "sku", "title", "status", "price", "currency", "category", "tags",
            "short_description", "description_html", "image_1", "image_2", "image_3", "image_4",
            "seo_title", "seo_description", "missing"]
    with open(OUT / "products.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(cols)
        for p in products:
            im = [i["src"] for i in p["images"]] + [""] * 4
            w.writerow([p["id"], p["slug"], p["sku"], p["title"], p["status"], p["price"], p["currency"],
                        p["category"], ";".join(p["tags"]), p["short_description"], p["description_html"],
                        im[0], im[1], im[2], im[3], p["seo"]["title"], p["seo"]["description"],
                        ";".join(p["missing"])])
    write_preview(products)
    write_datasheets(products)
    for p in products:
        print(f"{p['status']:6} {p['slug']:45} {len(p['images'])} photos  ${p['price']}  missing: {', '.join(p['missing']) or '-'}")


if __name__ == "__main__":
    main()
