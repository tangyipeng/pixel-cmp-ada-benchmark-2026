#!/usr/bin/env python3
"""Minimal Playwright reference script to test California Sec-GPC: 1 tracking leaks and save a DevTools .har file."""
import re
import sys
from playwright.sync_api import sync_playwright

TRACKERS = {
    "Meta Pixel": re.compile(r"facebook\.com/tr|connect\.facebook\.net", re.I),
    "TikTok Pixel": re.compile(r"analytics\.tiktok\.com", re.I),
    "Microsoft Clarity": re.compile(r"clarity\.ms", re.I),
    "Hotjar": re.compile(r"hotjar\.(com|io)", re.I),
    "GA4 / Google Ads": re.compile(r"google-analytics\.com/g/collect|googleadservices\.com/pagead/conversion", re.I),
}


def check_gpc(url: str, har_out: str = "gpc_capture.har") -> None:
    hits = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_har_path=har_out,
            record_har_content="omit",
            extra_http_headers={"Sec-GPC": "1", "DNT": "1"},
        )
        context.add_init_script(
            "Object.defineProperty(navigator, 'globalPrivacyControl', {value: true, configurable: true});"
        )
        page = context.new_page()
        page.on("request", lambda r: [hits.__setitem__(k, hits.get(k, 0) + 1) for k, pat in TRACKERS.items() if pat.search(r.url)])
        page.goto(url, wait_until="domcontentloaded", timeout=20000)
        page.wait_for_timeout(4000)
        context.close()
        browser.close()

    print(f"Audited under Sec-GPC: 1 -> {url}")
    print(f"Saved Chrome DevTools HAR -> {har_out}")
    print("Observed trackers:", hits or "None")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 check_gpc_har.py https://yourdomain.com")
        sys.exit(1)
    check_gpc(sys.argv[1])
