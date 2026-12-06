#!/usr/bin/env python3
"""Screenshot the site on iPhone sizes using WebKit (Safari's engine), no iPhone needed.

    pip install playwright && python -m playwright install webkit
    python tools/iphone_check.py                      # tests the local preview (http://127.0.0.1:8790)
    python tools/iphone_check.py https://rawanhassan-99.github.io/qebox-website

Screenshots go to iphone-shots/ (not committed). Also prints any JavaScript errors
and any page that is wider than the screen (horizontal scrolling).
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8790").rstrip("/")
OUT = Path(__file__).resolve().parent.parent / "iphone-shots"
DEVICES = ["iPhone SE", "iPhone 13", "iPhone 15 Pro Max"]
PAGES = {"ar": "/", "en": "/en/", "privacy": "/privacy/", "404": "/no-such-page/"}


def main():
    OUT.mkdir(exist_ok=True)
    problems = 0
    with sync_playwright() as p:
        browser = p.webkit.launch()
        for dev in DEVICES:
            ctx = browser.new_context(**p.devices[dev], reduced_motion="reduce")
            for name, path in PAGES.items():
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.goto(BASE + path, wait_until="networkidle")
                tag = f"{dev.replace(' ', '-')}_{name}"
                page.screenshot(path=OUT / f"{tag}_top.png")
                page.screenshot(path=OUT / f"{tag}_full.png", full_page=True, scale="css")

                wide = page.evaluate("document.documentElement.scrollWidth - innerWidth")
                if wide > 1:
                    print(f"[!] {tag}: page is {wide}px wider than the screen")
                    problems += 1
                for e in errors:
                    print(f"[!] {tag}: JS error: {e}")
                    problems += 1

                toggle = page.locator(".nav-toggle")
                if name in ("ar", "en") and toggle.is_visible():
                    toggle.click()
                    page.wait_for_timeout(400)
                    page.screenshot(path=OUT / f"{tag}_menu.png")
                page.close()
            ctx.close()
        browser.close()
    print(f"Done: screenshots in {OUT}" + (f" - {problems} problem(s) above" if problems else " - no problems found"))


if __name__ == "__main__":
    main()
