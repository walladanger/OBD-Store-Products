# Load these products on the website

Open `index.html` first: it is the finished catalogue page and links to every designed product page. `preview.html` is the raw data preview (every listing on one page).

## What's here

| File | Use |
| --- | --- |
| `products.json` | All products in one array: title, slug, SKU, price, short and full description (HTML), features, specs, compatibility, in the box, FAQ, images, SEO, plus the full `detail` block (protocols, coverage, tests, sourcing, compliance). The `internal` block is for you, not the page. |
| `products.csv` | Same products, one row each, for a spreadsheet or a database import (Supabase table import works). |
| `index.html` | Ready-to-publish catalogue page: cards for every product with photo, status, units tested and price, linking to its product page below. |
| `products/<slug>.html` | Ready-to-publish product page per item: gallery, price/status panel, at-a-glance, specs, protocols, coverage, test results, software, setup, packaging, sourcing, compliance, open questions, sources and document links. |
| `store-description.html` | The store catalogue description page: what is sold, each product's chip, USB ID, units tested and price, plus what "draft" means. Paste into the site's About / shop description page. |
| `store-description.md` | The same page as Markdown, for a README or docs page. |
| `images/<slug>/` | Web photos: `<slug>-N.jpg` (1600 px) and `<slug>-N-thumb.jpg` (600 px). |
| `descriptions/<slug>.html` | The full description on its own, to paste into a product editor. |
| `datasheets/<slug>-datasheet.pdf` | Designed one-page product sheet per product (also saved in each product folder). Linked from each product as `datasheet`. |

Only publish products whose `status` is `ready`. A `draft` lists what is still `missing`.

## Lovable site

1. Copy this whole `site-export` folder into the site's `public/products/` folder (through the GitHub repo the site syncs with, or Lovable's file upload).
2. Paste this prompt into Lovable:

```
Product data now lives in public/products/products.json (an array). Build the shop from it:
- Product list page: card per product with images[0].thumb, title, price (currency USD), short_description. Hide products whose status is not "ready" unless the URL has ?preview=1.
- Product page at /products/:slug: image gallery (images[].src, thumbs from images[].thumb, alt from images[].alt), title, price, SKU, short_description, then description_html rendered as HTML, and an "Add to cart" button.
- Add a "Download data sheet (PDF)" link to the file in the product's datasheet field.
- Use seo.title and seo.description for the page <title> and meta description.
- Never show the "internal" field on the site.
- Show `status_note` at the top of every product page with `status` = "draft" (it states how many units have been tested and that no price is set).
- Image paths in the JSON are relative to public/products/ (e.g. images/<slug>/<slug>-1.jpg -> /products/images/...).
Keep the existing look and cart; only replace the product source.
```

## Shopify / WooCommerce

Use `products.csv`. Upload the photos from `images/` first, then point the image columns at the uploaded URLs.

## Updating

Change a product's text or price in `tools/build_site_export.py` (LISTINGS) or its `product.json`, then run `python tools/build_site_export.py` (needs Python, Pillow and ReportLab: `pip install pillow reportlab`); it rebuilds the JSON, CSV, photos, preview and data sheets, or ask Claude to rebuild it.

Stock status (chip, USB ID, units tested, status, price) comes from `catalog.csv`, not from the
listing text. Update `catalog.csv` when a unit passes its test or a price is set, then rebuild. The
store description page and each product's draft note are generated from those rows.
