# Knowledgebase: Handoff

Last updated: 2026-12-01
Project location: `workspaces/knowledgebase/` (this repo). Bran's existing library on the PC: `D:\0001_ICM` (not yet compared).
Active run: Resource intake system (web design breakdown, top-15 template capture, YouTube playlist intake)
Status: Built in the cloud; PC capture and merge with the PC library pending

## Next Action

Owner: Bran, or any agent session on the PC
Action: the open items below, in order.
Blocker: PC offline during the cloud session; YouTube connection not yet made.

## Open items

| # | Item | Done when |
|---|------|-----------|
| 1 | Connect YouTube in Composio (Bran's Google account) so the scheduled run can read the "Claude" playlists | Composio shows youtube active |
| 2 | Compare with `D:\0001_ICM`: if it already has a web design section or a knowledgebase, merge this structure into it (or this one into that) so there is one library, and record which is the source of truth here | Decision recorded |
| 3 | Capture Aura top 15 on the PC: `pip install playwright` then `python -m playwright install chromium`, then `python workspaces/knowledgebase/intake/capture_templates.py --listing https://www.aura.build/browse/templates --top 15 --out workspaces/knowledgebase/docs/web-design/templates/aura-build/2026-12-01-popular` | 15 desktop shots and meta.json files, or the failure noted here |
| 4 | Break down each captured template (TEMPLATES.md step 4) and update STYLES.md and PATTERNS.md; the Aura rows there are placed by title only | Breakdown column filled |
| 5 | Export the Free ones (4, 5, 6, 7, 8, 12, 13) from Aura with Bran's account, keep outside the repo, and work REBUILD-QUEUE.md | Queue rows moved on |
| 6 | First scheduled run is 2026-12-15 02:17 UTC: check its thread or PR | Run worked, or the failure fixed |

## Not verified

- `capture_templates.py` was tested only on a local fixture page (navigation, new tab and modal cards). Aura's real cards, sign-in walls and lazy loading are untested.
- The scheduled run's access to Composio and the GetAnyAPI transcript price are untested.
- Aura's popular order and counts were read once, on 2026-12-01.

## Evidence and Review

- Checks: `python -m pytest workspaces/knowledgebase/intake/tests` 8 passed in the cloud (with `CAPTURE_CHROMIUM` pointing at a local Chromium).
- `python -m hces find workspaces/knowledgebase "scroll lock animation"` puts the Scroll lock section first.
- Last skills audit: Never.
- Approval: Pending (PR review).
