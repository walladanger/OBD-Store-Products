# OBD Store Products

Master folder for the cables and tools sold on the OBD store. Each product has its own folder; each physical unit gets a test report inside it.

```
OBD-Store-Products/
  Identify-Cable.bat        double-click with a cable plugged in
  catalog.csv               one row per product: the index for the store site
  units-log.csv             one row per unit test (made by Identify-Cable.bat; appears after the first test)
  kkl-409-clip/             "KKL VAG-COM for 409.1", clip shell
    product.json            data for the store site
    SPEC.md                 spec sheet + listing draft
    SHEET.md                short product sheet (key facts, one page)
    PRODUCTION.md           verbose production detail (research, tests, sourcing, compliance)
    <id>-datasheet.pdf      designed one-page product sheet (PDF)
    photos/
    units/                  one .json + .txt report per unit tested
  kkl-409-screw/            "VAG KKL", screw shell with LED
  galletto-1260/            EOBD2 Galletto 1260 ECU flasher (FT232R, USB name "EOBD2")
  vag-can-pro/              VCP VAG CAN PRO V5.5.1 (FT245R + microcontroller; CAN, UDS, K-line)
    ...same layout (galletto-1260 and vag-can-pro keep their long-form spec in README.md)
  tools/
    build_site_export.py    regenerates everything below
    product_details.py      long-form research used by PRODUCTION.md and the product pages
    check_links.py          verifies that page links and images resolve
  site-export/
    index.html              finished catalogue page (cards -> product pages)
    products/<slug>.html    finished product page per item
    store-description.html  store catalogue description page (status, chips, prices)
    store-description.md    same page as Markdown
    products.json/.csv      per-product data for the shop
    descriptions/           per-product description HTML (paste-in fragments)
    datasheets/             designed one-page PDFs
```

## Catalogue status (keep this visible)

`catalog.csv` lists four products, all draft, none with a unit tested or a price:

- `kkl-409-clip` and `kkl-409-screw`: K-line KKL 409.1, FT232R, `0403:6001`
- `galletto-1260`: K-line EOBD2 ECU flasher, FT232R, `0403:6001`, USB name `EOBD2`
- `vag-can-pro`: VCP VAG CAN PRO, FT245R, CAN / UDS / K-line, `0403:6001`

| Product | Chip | USB ID | Units tested | Price | Status | Sheet |
| --- | --- | --- | --- | --- | --- | --- |
| `kkl-409-clip` | FTDI FT232R | `0403:6001` | 0 | not set | draft | `kkl-409-clip/SHEET.md` |
| `kkl-409-screw` | FTDI FT232R (stated; confirm on a unit) | `0403:6001` (stated; confirm) | 0 | not set | draft | `kkl-409-screw/SHEET.md` |
| `galletto-1260` | FTDI FT232R | `0403:6001` | 0 | not set | draft | `galletto-1260/SHEET.md` |
| `vag-can-pro` | FTDI FT245R + microcontroller | `0403:6001` | 0 | not set | draft | `vag-can-pro/SHEET.md` |

Draft means the identity is recorded but no unit report has been filed and no price is set. A
product becomes **ready** only when its folder holds a passing report in `units/`, its photos and
measured cable length are in, and a price is confirmed. The same status block is generated into
`site-export/store-description.html` and into each product's description on the site.

## Product documents

Each product has three documents at different depths:

| File | What it is |
| --- | --- |
| `SHEET.md` | the short, human-readable sheet: identity, protocols, coverage, setup, troubleshooting, draft listing, open questions |
| `PRODUCTION.md` | the verbose production detail: hardware notes, protocol background, full ECU/car coverage, test procedure and results, packaging, sourcing and pricing, compliance, open questions, sources |
| `<id>-datasheet.pdf` | the designed one-page product sheet, built from the same data |

The same content is published as `site-export/products/<slug>.html` and linked from
`site-export/index.html`. Galletto and VCP have no photos yet, so their pages use a labelled
placeholder rather than a stock image.

## Rebuild the site export

```
python tools/build_site_export.py   # needs Python, Pillow and ReportLab
python tools/check_links.py         # verifies links and image paths
```

`build_site_export.py` reads `catalog.csv` for stock status, `product.json` + `LISTINGS` for
listing text and `tools/product_details.py` for the long-form research, then rebuilds the JSON,
CSV, product pages, catalogue page, store description, photos and PDFs.

## `catalog.csv` columns

| Column | Meaning |
| --- | --- |
| `id`, `name`, `folder` | product key and folder |
| `label_text` | text printed on the shell or label |
| `shell`, `led`, `chip`, `vid_pid`, `usb_product_string` | physical and USB identity |
| `cable_length_m` | measured length, blank until measured |
| `units_tested` | number of units with a filed passing report (0 = none) |
| `status` | `draft` until a unit passes and a price is set |
| `price_usd` | blank until the price is confirmed |
| `sku`, `category` | store identifiers |
| `usb_serial_first_unit`, `com_port_first_unit`, `driver_first_unit` | first-unit bench identification |
| `vehicle_connector`, `host_connector` | plugs at each end |
| `protocols`, `not_supported` | what it talks to, and what it does not |
| `vehicle_coverage` | cars or ECUs the product is meant for |
| `software`, `power` | software and power notes |
| `cable_colour`, `photos_count` | physical description |
| `identity_checked`, `echo_test`, `elm327_test` | what has actually been tested |
| `sheet`, `notes` | link to the product sheet and caveats |
| `slug`, `datasheet` | store URL slug and printable data sheet |
| `suggested_price_usd` | listing suggestion only; `price_usd` stays blank until a price is confirmed |
| `market_reference` | market price note from the listing research |

## Add a unit

1. Plug the cable into the PC.
2. Double-click `Identify-Cable.bat`.
3. Pick the product (or type a new name: a new product folder is made).
4. Give it a tag (A1, A2 …). Optional checks: ELM327 probe (ATZ / ATI), and the K-line echo test with 12 V on OBD pin 16 (car with ignition off).
5. The report saves in `<product>/units/`.

## Add a product

Run `Identify-Cable.bat`, choose "New cable type", then drop its photos into `<new-product>/photos/`. `product.json` and `SPEC.md` are written from the first report.
