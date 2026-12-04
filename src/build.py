#!/usr/bin/env python3
"""Build the QEBOX Market website into ../dist.

    pip install jinja2 qrcode
    python3 src/build.py

Edit copy in content.py, layout in templates/, styles in static/assets/.
"""
import json, shutil, time
from pathlib import Path
from urllib.parse import urlparse

import qrcode
import qrcode.image.svg
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

import content as c

SRC = Path(__file__).resolve().parent
DIST = SRC.parent / "dist"
SITE = c.SITE_URL.rstrip("/")
VERSION = time.strftime("%Y%m%d%H%M")

env = Environment(loader=FileSystemLoader(SRC / "templates"), autoescape=select_autoescape(["html"]),
                  trim_blocks=True, lstrip_blocks=True)
ICONS = {k: Markup(v) for k, v in c.ICONS.items()}

# path of each page per language, relative to the site root
PAGES = {
    "home":    {"ar": "index.html", "en": "en/index.html"},
    "privacy": {"ar": "privacy/index.html", "en": "en/privacy/index.html"},
    "returns": {"ar": "returns/index.html", "en": "en/returns/index.html"},
}


def url_of(path):
    """Public URL for a page path (directory style)."""
    return SITE + "/" + path.replace("index.html", "")


def rel(from_path, to_path):
    """Relative link between two page files, e.g. en/index.html -> privacy/index.html."""
    depth = from_path.count("/")
    return "../" * depth + to_path


def jsonld(t):
    org = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "GroceryStore",
                "@id": SITE + "/#store",
                "name": t["brand"],
                "url": url_of(PAGES["home"][t["lang"]]),
                "logo": SITE + "/assets/img/logo.png",
                "image": SITE + "/assets/img/og-image.jpg",
                "description": t["description"],
                "telephone": c.HOTLINE,
                "email": c.EMAIL,
                "hasMap": c.BRANCH_MAP_URL,
                "address": {"@type": "PostalAddress", "streetAddress": t["address"], "postalCode": c.POSTAL_CODE,
                            "addressLocality": "Alexandria", "addressCountry": "EG"},
                "areaServed": {"@type": "City", "name": "Alexandria"},
                "sameAs": [c.FACEBOOK, c.INSTAGRAM, c.IOS_URL, c.ANDROID_URL],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]],
            },
        ],
    }
    return Markup(json.dumps(org, ensure_ascii=False).replace("</", "<\\/"))


def area_columns(n=6):
    """Split the areas into n columns for the animated wall."""
    return [c.AREAS[i::n] for i in range(n)]


def ctx(lang, key):
    t = c.T[lang]
    here = PAGES[key][lang]
    names = dict(c.AREAS)
    return dict(
        t=t, c=c, icons=ICONS, v=VERSION, site=SITE, cats=c.CATEGORIES,
        rotate_areas=[a if lang == "en" else names[a] for a in c.ROTATE_AREAS],
        root="../" * here.count("/"),
        home=rel(here, PAGES["home"][lang]),
        other_url=rel(here, PAGES[key][t["other"]]),
        privacy_url=rel(here, PAGES["privacy"][lang]),
        returns_url=rel(here, PAGES["returns"][lang]),
        canonical=url_of(here),
        alt_ar=url_of(PAGES[key]["ar"]), alt_en=url_of(PAGES[key]["en"]),
    )


def write(path, html):
    out = DIST / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def main():
    # Empty dist/ but keep the folder itself, so a running preview server or host sync isn't broken
    DIST.mkdir(exist_ok=True)
    for child in DIST.iterdir():
        shutil.rmtree(child) if child.is_dir() else child.unlink()
    shutil.copytree(SRC / "static", DIST, dirs_exist_ok=True)

    # One QR code for both stores: it opens /app/, which redirects by device.
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=1)
    qr.add_data(SITE + "/app/")
    qr.make(fit=True)
    qr.make_image(image_factory=qrcode.image.svg.SvgPathImage, fill_color="#00352F").save(DIST / "assets/img/qr-app.svg")

    for lang in ("ar", "en"):
        t = c.T[lang]
        home = ctx(lang, "home")
        write(PAGES["home"][lang], env.get_template("index.html").render(
            **home, page_title=t["title"], jsonld=jsonld(t), areas=c.AREAS, area_columns=area_columns()))
        for key in ("privacy", "returns"):
            write(PAGES[key][lang], env.get_template("policy.html").render(
                **ctx(lang, key), page_title=t[key + "_title"], page_desc=t[key + "_desc"],
                heading=t[key], body=t[key + "_body"]))

    # 404 page (Arabic default, served by the host for unknown paths); absolute asset paths
    nf = ctx("ar", "home")
    base = urlparse(SITE).path.rstrip("/") + "/"   # "/" on a domain, "/qebox-website/" on GitHub Pages
    nf.update(root=base, home=base, other_url=base + "en/", privacy_url=base + "privacy/", returns_url=base + "returns/")
    write("404.html", env.get_template("404.html").render(**nf, page_title=c.T["ar"]["not_found_title"], noindex=True))

    write("app/index.html", env.get_template("app.html").render(c=c, v=VERSION, ar=c.T["ar"], en=c.T["en"]))

    # sitemap with ar/en alternates and the build date
    today = time.strftime("%Y-%m-%d")
    urls = ""
    for p in PAGES.values():
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{url_of(p[l])}"/>'
                       for h, l in (("ar", "ar"), ("en", "en"), ("x-default", "ar")))
        for l in ("ar", "en"):
            urls += f"<url><loc>{url_of(p[l])}</loc><lastmod>{today}</lastmod>{alts}</url>"
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          f'xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /app/\nSitemap: {SITE}/sitemap.xml\n")
    # Hosting config: long cache for fingerprinted assets, short for HTML, basic security headers.
    shutil.copy(SRC / "hosting" / "_headers", DIST / "_headers")
    shutil.copy(SRC / "hosting" / ".htaccess", DIST / ".htaccess")
    print("Built", sum(1 for _ in DIST.rglob("*") if _.is_file()), "files into", DIST)


if __name__ == "__main__":
    main()
