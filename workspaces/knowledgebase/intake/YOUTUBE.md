# YouTube playlist intake

<!-- keywords: youtube, playlist, Claude playlist, video intake, scheduled, every two weeks, ledger, processed videos -->
Every video in the owner's YouTube playlists whose name starts with "Claude" goes through intake once. A scheduled cloud run does this on the 1st and 15th of each month and opens a pull request; merging it is the owner's confirmation (Filing step 6 in [../CONTEXT.md](../CONTEXT.md)).

## Needs

- YouTube read access to the owner's account. In the cloud: the Composio YouTube connection (`YOUTUBE_LIST_USER_PLAYLISTS`, `YOUTUBE_LIST_PLAYLIST_ITEMS`). Private playlists are only visible with it.
- A transcript source. Cloud: Composio GetAnyAPI `GETANYAPI_YOUTUBE_VIDEO_TRANSCRIPT` (paid, set `max_cost_usd` to 0.05 per video and stop the run if the total passes 2.00 USD). PC: the `youtube-study-notes` skill or `yt-dlp --write-auto-subs --skip-download`.

## Run

1. List playlists (page through all of them). Keep those where `python intake/ledger.py match "<title>"` prints yes: the title, trimmed, starts with "Claude" in any letter case.
2. List every video in those playlists. Write the ids, one per line, to a temp file.
3. `python intake/ledger.py pending intake/youtube-ledger.jsonl <ids file>` prints only the ids still to do: never seen, or failed fewer than 3 times. Done and skipped ids are ignored. Stop here if it prints nothing.
4. For each pending video: get title, channel, description and transcript; write a breakdown in our own words (what it teaches, steps, tools named, links from the description, timestamps of the key parts); file it by subject per Filing (web design videos also add "Seen in" rows to STYLES.md or PATTERNS.md; any website the video recommends goes through [WEBSITE.md](WEBSITE.md)). Never store the transcript itself.
5. After each video, record it so a crash does not redo finished work:
   `python intake/ledger.py record intake/youtube-ledger.jsonl --id <id> --status done --playlist "<name>" --title "<title>" --out <path>`
   Use `--status failed --note "<why>"` when it fails (no transcript, private, removed) and `--status skipped --note "<why>"` for videos that are not worth filing (music, duplicates).
6. Commit to a branch named `intake/youtube-<date>`, open a pull request listing what was filed where, what failed and what it cost.

## Ledger

`youtube-ledger.jsonl` keeps one JSON line per event; the newest line for a video id wins. A video moved between playlists is still done once. To redo a video, record it with `--status redo`; that also resets its failure count.
