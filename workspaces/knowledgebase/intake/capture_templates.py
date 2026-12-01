"""Screenshot the top N templates of a template site (runs on the PC, needs Playwright + Chromium).

    python capture_templates.py --listing URL --top 15 --out DIR [--card-selector CSS] [--storage-state FILE]
    python capture_templates.py --urls urls.txt --out DIR

Listing mode opens the listing, clicks card N, captures whatever opens (new page, same-page
navigation, or a modal), then returns to the listing for card N+1. The default card selector
matches Aura's preview images. For each template it writes, in DIR:
    NN-<slug>-desktop.png   full page at 1440 wide
    NN-<slug>-mobile.png    full page at 390 wide (only when the template has its own URL)
    NN-<slug>.meta.json     url, title, top fonts, top colours
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

AURA_CARDS = 'img[alt^="Preview for"]'

STYLE_PROBE = """() => {
  const fonts = {}, colors = {};
  const bump = (m, k) => { if (k) m[k] = (m[k] || 0) + 1; };
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const s = getComputedStyle(el);
    if (el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) {
      bump(fonts, s.fontFamily.split(',')[0].replace(/["']/g, '').trim());
      bump(colors, s.color);
    }
    if (s.backgroundColor !== 'rgba(0, 0, 0, 0)') bump(colors, s.backgroundColor);
  }
  const top = (m, n) => Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, n).map(e => e[0]);
  return { fonts: top(fonts, 5), colors: top(colors, 8) };
}"""


def slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:60] or "template"


def shoot(page, out: Path, n: int, name: str, mobile: bool) -> dict:
    stem = f"{n:02d}-{slug(name)}"
    page.wait_for_load_state("networkidle", timeout=30000)
    page.set_viewport_size({"width": 1440, "height": 900})
    page.screenshot(path=str(out / f"{stem}-desktop.png"), full_page=True)
    meta = {"rank": n, "name": name, "url": page.url, "title": page.title(), **page.evaluate(STYLE_PROBE)}
    if mobile:
        page.set_viewport_size({"width": 390, "height": 844})
        page.wait_for_timeout(800)
        page.screenshot(path=str(out / f"{stem}-mobile.png"), full_page=True)
        page.set_viewport_size({"width": 1440, "height": 900})
    (out / f"{stem}.meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta


def from_urls(ctx, urls: list[str], out: Path) -> list[dict]:
    page = ctx.new_page()
    done = []
    for n, url in enumerate(urls, 1):
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        done.append(shoot(page, out, n, page.title() or url, mobile=True))
        print(f"{n:02d} {url}")
    return done


def from_listing(ctx, listing: str, selector: str, top: int, out: Path) -> list[dict]:
    page = ctx.new_page()
    done = []
    for n in range(1, top + 1):
        page.goto(listing, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector(selector, timeout=30000)
        cards = page.locator(selector)
        while cards.count() < n:
            before = cards.count()
            page.mouse.wheel(0, 4000)
            page.wait_for_timeout(1500)
            if cards.count() == before:
                raise SystemExit(f"listing shows only {before} cards for selector {selector!r}, wanted {top}")
        card = cards.nth(n - 1)
        name = (card.get_attribute("alt") or card.inner_text() or f"template-{n}").removeprefix("Preview for ").strip()
        start_url, pages_before = page.url, len(ctx.pages)
        card.scroll_into_view_if_needed()
        card.click()
        page.wait_for_timeout(2500)
        if len(ctx.pages) > pages_before:
            target, own_url = ctx.pages[-1], True
        else:
            target, own_url = page, page.url != start_url
        meta = shoot(target, out, n, name, mobile=own_url)
        meta["opened_as"] = "new page" if target is not page else ("navigation" if own_url else "modal")
        (out / f"{n:02d}-{slug(name)}.meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        if target is not page:
            target.close()
        done.append(meta)
        print(f"{n:02d} {name} ({meta['opened_as']}) {meta['url']}")
    return done


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--listing")
    src.add_argument("--urls", type=Path)
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--card-selector", default=AURA_CARDS)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--storage-state", type=Path, help="Playwright storage state JSON from a signed-in session")
    a = ap.parse_args(argv)

    from playwright.sync_api import sync_playwright

    a.out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        exe = os.environ.get("CAPTURE_CHROMIUM")  # optional path to a Chromium binary
        browser = pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
        ctx = browser.new_context(storage_state=str(a.storage_state) if a.storage_state else None,
                                  viewport={"width": 1440, "height": 900})
        if a.urls:
            urls = [l.strip() for l in a.urls.read_text(encoding="utf-8").splitlines() if l.strip()]
            done = from_urls(ctx, urls[: a.top], a.out)
        else:
            done = from_listing(ctx, a.listing, a.card_selector, a.top, a.out)
        browser.close()
    (a.out / "capture.json").write_text(json.dumps(done, indent=2), encoding="utf-8")
    print(f"captured {len(done)} into {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
