---
title: Rebuild queue
date: 2026-12-01
status: draft
---

# Rebuild queue

<!-- keywords: reverse engineer, rebuild template, recreate landing page, clone layout, template plan -->
Templates and effects worth rebuilding ourselves that were too big to do during intake. "Rebuild" means our own code from the screenshot and breakdown, never a copy of paid or pro source.

## Quick or queued

During intake, rebuild on the spot only when all of these hold; otherwise add a row here:
- one page, mostly static, no WebGL or shader;
- we have a full-page screenshot and a breakdown;
- it fits in about 20 minutes as a single HTML file with Tailwind from a CDN.

## How to work a row

1. Read the template's breakdown file and screenshots.
2. Build the sections in the breakdown's Layout order as one HTML file in `templates/<source>/<run>/rebuild/NN-<slug>.html`.
3. Match palette and type from the breakdown; use React Bits or plain CSS for the motion listed.
4. Screenshot the rebuild beside the original and note the gaps in the breakdown file.
5. Mark the row done with the date.

## Queue

| Added | Template | Capture | Why queued | Plan | Status |
|-------|----------|---------|------------|------|--------|
| 2026-12-01 | Aura top 15 (all 15) | [CAPTURE.md](templates/aura-build/2026-12-01-popular/CAPTURE.md) | No screenshots yet: the cloud cannot load Aura | After the PC capture, sort by size: static Free ones first (4, 5, 6, 7, 8, 12, 13), then Pro and Paid layouts from screenshots only | waiting on capture |
