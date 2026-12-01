# Template capture (top 15)

<!-- keywords: top 15 templates, screenshot templates, download templates, reverse engineer, capture templates, aura -->
For template marketplaces such as Aura: capture the 15 most popular templates of one category so their styles and patterns land in the library.

## 1. Pick the set (cloud or PC)

- Choose one category and the site's popularity sort. Prefer a free filter when the site has one, so every template can be exported and rebuilt.
- Read the listing (Firecrawl in the cloud) and write `docs/web-design/templates/<site>/<date>-<category>/CAPTURE.md` with rank, name, creator, access (Free, Pro, Paid), views and the page or preview image URL. Use [the Aura capture](../docs/web-design/templates/aura-build/2026-12-01-popular/CAPTURE.md) as the format.

## 2. Screenshot (PC)

The cloud container cannot load most template sites. On the PC:

```
python workspaces/knowledgebase/intake/capture_templates.py --listing <listing url> --top 15 --out <capture folder>
```

It opens the listing in Chromium (Playwright), opens the top cards in order, and saves a desktop (1440 wide, full page) and mobile (390 wide) screenshot plus `meta.json` with the page URL, title, the fonts and the most used colours. If a site needs sign-in, pass `--storage-state <file>` saved from a signed-in session. If card opening fails on a site, pass `--urls urls.txt` (one template URL per line) instead of `--listing`.

## 3. Download (PC, Free templates only)

For Free templates, use the site's own export (Aura: Remix, then Export HTML) from the owner's account and keep the export on the PC outside the repo. Never download Pro or Paid source unless the owner owns it, and never commit it.

## 4. Break down (agent)

For each template, read the screenshots and `meta.json`, and write `NN-<slug>.md` in the format at the end of CAPTURE.md. Then add "Seen in" rows to STYLES.md and PATTERNS.md and fill the Shots and Breakdown columns.

## 5. Rebuild or queue

Follow the quick-or-queued rule in [REBUILD-QUEUE.md](../docs/web-design/REBUILD-QUEUE.md). Anything not rebuilt gets a row with a plan; nothing is silently skipped.
