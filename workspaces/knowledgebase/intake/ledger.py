"""Processed-video ledger for YouTube intake.

One JSON line per event in a .jsonl file; the newest line for a video id wins.

    python ledger.py match "<playlist title>" [--prefix Claude]  -> yes / no
    python ledger.py pending <ledger.jsonl> <ids.txt>   -> ids still to process
    python ledger.py record <ledger.jsonl> --id ID --status done|failed|skipped|redo [--playlist P] [--title T] [--out PATH] [--note N]
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

PREFIX = "claude"
STATUSES = ("done", "failed", "skipped", "redo")
MAX_FAILURES = 3


def is_claude_playlist(title: str, prefix: str = PREFIX) -> bool:
    return title.strip().lower().startswith(prefix.strip().lower())


def load(path: Path) -> list[dict]:
    if not path.exists():
        return []
    events = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError as e:
            raise SystemExit(f"{path}:{n}: bad ledger line: {e}")
    return events


def pending(events: list[dict], ids: list[str]) -> list[str]:
    latest: dict[str, str] = {}
    failures: dict[str, int] = {}
    for ev in events:
        vid, status = ev["id"], ev["status"]
        latest[vid] = status
        if status == "redo":
            failures[vid] = 0
        elif status == "failed":
            failures[vid] = failures.get(vid, 0) + 1
    out, seen = [], set()
    for vid in ids:
        if vid in seen:
            continue
        seen.add(vid)
        status = latest.get(vid)
        if status in (None, "redo") or (status == "failed" and failures[vid] < MAX_FAILURES):
            out.append(vid)
    return out


def record(path: Path, vid: str, status: str, **fields) -> dict:
    if status not in STATUSES:
        raise SystemExit(f"status must be one of {STATUSES}, got {status!r}")
    if not vid.strip():
        raise SystemExit("video id is empty")
    ev = {"id": vid.strip(), "status": status, "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    ev.update({k: v for k, v in fields.items() if v})
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    return ev


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("match")
    m.add_argument("title")
    m.add_argument("--prefix", default=PREFIX)
    p = sub.add_parser("pending")
    p.add_argument("ledger", type=Path)
    p.add_argument("ids", type=Path)
    r = sub.add_parser("record")
    r.add_argument("ledger", type=Path)
    r.add_argument("--id", required=True)
    r.add_argument("--status", required=True, choices=STATUSES)
    for opt in ("--playlist", "--title", "--out", "--note"):
        r.add_argument(opt)
    a = ap.parse_args(argv)
    if a.cmd == "match":
        print("yes" if is_claude_playlist(a.title, a.prefix) else "no")
    elif a.cmd == "pending":
        ids = [l.strip() for l in a.ids.read_text(encoding="utf-8").splitlines() if l.strip()]
        for vid in pending(load(a.ledger), ids):
            print(vid)
    else:
        record(a.ledger, a.id, a.status, playlist=a.playlist, title=a.title, out=a.out, note=a.note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
