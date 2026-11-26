# 2026 Empirical Benchmark: Tracking-Pixel Leaks, CMP Bypass & ADA Overlay Defects (N = 125 Live US Sites)

> **Hosted 30-Second Live Scanner:** [https://audit.hearthscalestudio.com/](https://audit.hearthscalestudio.com/)  
> **Full Web Benchmark Study:** [https://audit.hearthscalestudio.com/benchmarks/2026-pixel-cmp-ada-audit.html](https://audit.hearthscalestudio.com/benchmarks/2026-pixel-cmp-ada-audit.html)

This repository documents anonymized, first-party empirical findings from running an automated **3-State Headless Chromium HAR + DOM Audit** across **72 US medical/aesthetic websites** and **53 live US Shopify stores** in late 2026, alongside a minimal Playwright reference script to reproduce `Sec-GPC: 1` HAR capture locally.

---

## 1. Key Findings Summary (Anonymized, N = 125)

### Cohort A: US Medical, Dental & MedSpa Websites (`N = 72`)
| Metric | Observed Count | Share |
|---|---:|---:|
| Public booking/contact pages firing active trackers pre-consent | **45 / 72** | **62.5%** |
| Sites ignoring California Global Privacy Control (`Sec-GPC: 1`) | **43 / 72** | **59.7%** |
| Clickable "Reject All" banners that **still fired trackers after reload** | **7 / 9** | **77.8%** |
| Paid CMPs (`Osano`, `OneTrust`, `CookieYes`, `Complianz`) **still bypassed on cold load** | **6 / 9** | **66.7%** |
| Verified `<head>` race condition (`gtm.js` loads before CMP script) | **4 / 9** | **44.4%** |
| WordPress `PixelYourSite` hardcoding consent defaults to `granted` | **2** | — |

**Observed Pre-Consent Trackers across `N = 72`:**
- GA4 / Google Ads (`g/collect`, conversion pings): **40**
- Meta Pixel (`facebook.com/tr`): **19**
- Session Replay (`Microsoft Clarity` 7 + `FullStory` 3 + `Hotjar` 2): **12**
- CallRail / Call Tracking: **12**
- Third-Party Chat Widgets: **11**
- Bing UET: **5** | TikTok Pixel: **4**

### Cohort B: US Shopify Ecommerce Stores (`N = 53` Accessible Stores)
- **30.2% (16/53)** already deployed server-side proxies (`Elevar` / `Stape`) for Meta/GA4, yet client-side **Microsoft Clarity, TikTok Pixel, and Klaviyo** scripts frequently bypassed native Shopify privacy banners after clicking Decline/Reject and reloading.
- Multiple stores running paid ADA overlay widgets (`accessiBe`, `UserWay`) still retained **5–10+ unlabeled interactive `<button>` elements** and missing image `alt` attributes in the rendered mobile DOM.

---

## 2. 4-Way Verification Comparison (2026)

| Method | Tests `Sec-GPC: 1` & Reject Reload? | Catches GTM-Before-CMP Race? | Audits DOM Behind ADA Overlays? | Typical Cost |
|---|---|---|---|---|
| **CMP / Plugin Dashboard** | No (self-reported) | No | Widget-only | $10–$49/mo |
| **Manual Chrome DevTools** | Only if GPC spoofed cleanly | Yes (manual diff) | Manual Lighthouse/axe | $150–$300/hr |
| **Enterprise Proxy (Freshpaint / OneTrust)** | Yes (managed proxy) | Yes | No | $500–$2,500+/mo |
| **[TagProof 3-State HAR Audit](https://audit.hearthscalestudio.com/)** | **Yes (Cold + GPC + Reject `.har`)** | **Yes (`gtm.js` + `pysOptions`)** | **Yes (+ `robots.txt` AI bots)** | **$39 one-time (No sub)** |

---

## 3. Minimal Local Reproduction Script (`check_gpc_har.py`)

Run locally with Playwright Python to record a real California `Sec-GPC: 1` HAR capture:

```bash
pip install playwright
playwright install chromium
python3 check_gpc_har.py https://example.com
```

Don't want to configure headless Chromium locally or parse raw HAR/GTM/DOM outputs by hand? Run the hosted 30-second 3-state audit free (zero signup required) at **[https://audit.hearthscalestudio.com/](https://audit.hearthscalestudio.com/)**.

---

## Disclaimer
Automated public browser observation and technical diagnostics only. Zero Protected Health Information (PHI) or private customer records were accessed or stored. Not legal advice.
