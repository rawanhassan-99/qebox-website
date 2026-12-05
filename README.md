# QEBOX Market — informative website

Static, bilingual (Arabic RTL default + English LTR) marketing site. No backend, no cart.

## Structure
- `dist/` — ready to upload to any static host (Netlify, Vercel, Cloudflare Pages, cPanel, S3).
- `src/content.py` — ALL text (AR + EN), links, contact details, categories, delivery areas.
- `src/templates/` — Jinja2 layouts:
  - `base.html`, `index.html` (just lists the sections), `policy.html`, `404.html`, `app.html` (QR redirect)
  - `sections/` — one file per homepage section (hero, why, categories, how, app, offers, areas, about, faq, download)
  - `partials/` — header, footer, store buttons, truck illustration, and `ui.html` (macros: icons,
    category tiles, the live HTML app mock-up and the order-tracking card)
- `src/static/assets/` — CSS, JS, fonts, images. Category images in `img/cats/` are transparent
  cut-outs (labels are real text, so they follow the page language).
- `src/hosting/` — `_headers` (Netlify / Cloudflare Pages) and `.htaccess` (Apache / cPanel): caching + security headers.
- `src/build.py` — rebuilds `dist/` (empties it first; never edit `dist/` by hand).

## Rebuild after editing
    pip install jinja2 qrcode
    python3 src/build.py

## Deploy
**GitHub Pages (main):** https://rawanhassan-99.github.io/qebox-website/
Every push to `main` runs `.github/workflows/pages.yml`, which builds `src/` and publishes `dist/`.
Just edit `src/`, commit and push. (`dist/` is not stored in git.)

**Cloudflare (backup copy):** https://qebox-market.qebox-demo-worker.workers.dev — `py src/build.py && npx wrangler deploy`.
Its canonical links point to the GitHub address while `SITE_URL` is set to it.

If you connect your own domain, set `SITE_URL` to it and push.

## Before going live
1. Set `SITE_URL` in `src/content.py` to the real domain, then rebuild. It drives canonical/hreflang
   tags, the sitemap, and the unified QR code (which points to `SITE_URL/app/` and redirects
   iPhone users to the App Store and Android users to Google Play).
2. Replace the store buttons with the official App Store / Google Play badge artwork.
3. Category images are AI-upscaled (4x) cut-outs of the app tiles. If the design team has the original
   artwork, drop transparent PNG/WebP files with the same names into `img/cats/`. The phone screens are
   built in HTML (no screenshots), so they are always sharp and bilingual. `img/app/` is no longer used.
4. Confirm the delivery areas list (taken from the test dashboard) matches production.

## Pages
`/` (AR), `/en/`, `/privacy/`, `/returns/`, `/en/privacy/`, `/en/returns/`, `/app/` (store redirect for the QR code), `/404.html`.

## Test on iPhone (no iPhone needed)

Uses WebKit, the engine Safari uses on every iPhone, to screenshot the site on iPhone SE, 13 and 15 Pro Max sizes.
It also reports JavaScript errors and pages that scroll sideways.

    pip install playwright
    python -m playwright install webkit
    python tools/iphone_check.py                    # local preview at http://localhost:8765
    python tools/iphone_check.py https://rawanhassan-99.github.io/qebox-website

Screenshots are saved in iphone-shots/ (not committed).
