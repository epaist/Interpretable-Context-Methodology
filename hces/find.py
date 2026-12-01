"""Keyword find (Pattern 18): the free first hop before reading reference files.

  python -m hces find WORKSPACE_DIR "task text"            pointers to the best matching sections, one line each
  python -m hces find WORKSPACE_DIR "task text" --load     the matched sections themselves
  python -m hces.find --bench                              recall and tokens on the stage 05 instruction questions

Every markdown file under the folder is cut into heading sections (hces.sections) and ranked by BM25 keyword
match on the section text and its heading trail. No model, no embeddings, no index file to keep in sync: the
files are the index, so nothing drifts (Pattern 5). An author adds words a section does not use with a comment
inside it, which the search reads like any other text:

  <!-- keywords: refund, money back, chargeback -->

It misses what no word in the section names. The HCES gate (Pattern 16) is the step for that.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import time
from collections import Counter
from pathlib import Path

from hces.sections import split_sections

SKIP_PARTS = {"output", "kb", "__pycache__", ".git", "node_modules"}
WORD = re.compile(r"[a-z0-9]+")
STOP = set("""a an and are as at be by can do does for from has have how i if in into is it its may must not of on or
should so that the their then there these this to use used uses what when where which who why will with without you
your""".split())
K1, B = 1.2, 0.75
TOP = 10


def tokens(text: str) -> int:
    """Rough token count: characters / 4."""
    return max(1, len(text) // 4)


def stem(w: str) -> str:
    """Light stemming so 'placeholders' finds 'placeholder'."""
    for suf in ("ies", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)] + ("y" if suf == "ies" else "")
    return w


def terms(text: str) -> list[str]:
    return [stem(w) for w in WORD.findall(text.lower()) if w not in STOP and len(w) > 1]


def describe(body: str, limit: int = 90) -> str:
    """First prose line under the heading, cut short: what a pointer shows before the section is opened."""
    fence = False
    for line in body.splitlines()[1:]:
        s = line.strip()
        if s.startswith("```"):
            fence = not fence
            continue
        if fence or not s or s.startswith(("|", "<!--", "#", "---")):
            continue
        s = re.sub(r"[*`]", "", s).lstrip("-> ")
        return s if len(s) <= limit else s[: limit - 3].rsplit(" ", 1)[0] + "..."
    rows = [l.strip() for l in body.splitlines() if l.strip().startswith("|") and not set(l.strip()) <= set("|-: ")]
    if len(rows) > 1:  # a table-only section: show its first data row
        s = " / ".join(c.strip() for c in rows[1].strip("|").split("|") if c.strip())
        s = re.sub(r"[*`]", "", s)
        return s if len(s) <= limit else s[: limit - 3].rsplit(" ", 1)[0] + "..."
    return ""


def section(sid: str, trail: list[str], body: str) -> dict:
    return {"id": sid, "trail": trail, "body": body, "tokens": tokens(body), "tf": Counter(terms(" ".join(trail) + "\n" + body))}


def load(folder: Path) -> list[dict]:
    """Every heading section of every markdown file under the folder, ids as file#heading."""
    out = []
    for f in sorted(folder.rglob("*.md")):
        rel = f.relative_to(folder)
        if SKIP_PARTS & set(rel.parts):
            continue
        for trail, body in split_sections(f.read_text(encoding="utf-8")):
            out.append(section(f"{rel.as_posix()}#{trail[-1] if trail else '(top)'}", trail, body))
    if not out:
        raise FileNotFoundError(f"No markdown sections under {folder}")
    return out


def search(secs: list[dict], task: str, top: int = TOP) -> list[tuple[float, dict]]:
    """BM25 over the sections; only sections sharing at least one word with the task come back."""
    n = len(secs)
    df = Counter(w for s in secs for w in s["tf"])
    avg = sum(sum(s["tf"].values()) for s in secs) / n
    q = set(terms(task))
    out = []
    for s in secs:
        ln = sum(s["tf"].values())
        score = 0.0
        for w in q:
            tf = s["tf"].get(w, 0)
            if tf:
                idf = math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5))
                score += idf * tf * (K1 + 1) / (tf + K1 * (1 - B + B * ln / avg))
        if score > 0:
            out.append((score, s))
    out.sort(key=lambda x: -x[0])
    return out[:top]


def bench(top: int = TOP) -> str:
    """Stage 05's 30 instruction questions (24 answerable) against its 201 sections. Gold = any section holding an
    evidence quote, as in hces.instr. Writes keyword-find.md next to retrieval.md."""
    from hces.sections import output_dir

    d = output_dir()
    units = [json.loads(l) for l in (d / "sections.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    qs = [json.loads(l) for l in (d / "questions.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    secs = [section(u["id"], u["trail"], u["text"].split("\n\n", 1)[1]) for u in units]
    for s, u in zip(secs, units):
        s["tokens"] = u["tokens"]  # the same token counts as retrieval.md, so the numbers compare
    norm = lambda s: " ".join(s.split())
    total = sum(s["tokens"] for s in secs)
    lines = ["# Instruction Files: Keyword Find", "",
             f"{len(secs)} sections, {total:,} tokens. `python -m hces.find --bench`. No model, no embeddings. "
             "Gold caught = at least one section holding an evidence quote is in the top k. "
             "Pointer tokens = the one-line pointers an agent reads before opening anything.", "",
             "| Top k | Gold caught | Misses | Median tokens loaded | Max tokens loaded | Pointer tokens | Median ms |",
             "|-------|-------------|--------|----------------------|-------------------|----------------|-----------|"]
    for k in sorted({3, 5, top}):
        hit, miss, loaded, ptr, ms = 0, [], [], [], []
        for q in qs:
            if not q["answerable"]:
                continue
            gold = {u["id"] for u in units for e in q["evidence"] + q.get("alt_evidence", []) if norm(e) in norm(u["text"])}
            t0 = time.perf_counter()
            r = search(secs, q["question"], k)
            ms.append((time.perf_counter() - t0) * 1000)
            ids = {s["id"] for _, s in r}
            if ids & gold:
                hit += 1
            else:
                miss.append(q["id"].rsplit("/", 1)[-1])
            loaded.append(sum(s["tokens"] for _, s in r))
            ptr.append(sum(tokens(f"{s['id']}  {describe(s['body'])}") for _, s in r))
        med = lambda xs: sorted(xs)[len(xs) // 2]
        lines.append(f"| {k} | {hit} of 24 | {', '.join(miss) or 'none'} | {med(loaded):,} | {max(loaded):,} | "
                     f"{med(ptr)} | {med(ms):.1f} |")
    # The dropped design: a glossary of heading, **bold** and `code` terms per section, searched the same way.
    bold, code = re.compile(r"\*\*([^*\n]{2,60})\*\*"), re.compile(r"`([^`\n]{2,40})`")
    gl = []
    for s in secs:
        kw = s["trail"] + bold.findall(s["body"]) + code.findall(s["body"])
        gl.append({**s, "tf": Counter(terms(" ".join(kw))), "kw": kw})
    index_tokens = sum(tokens(f"| {', '.join(g['kw'])} | `{g['id']}` | {describe(g['body'])} | {g['tokens']} |") for g in gl)
    caught = {}
    for k in (5, 10):
        caught[k] = sum(1 for q in qs if q["answerable"] and {s["id"] for _, s in search(gl, q["question"], k)}
                        & {u["id"] for u in units for e in q["evidence"] + q.get("alt_evidence", []) if norm(e) in norm(u["text"])})
    lines += ["", f"Dropped design, a glossary of heading, bold and code terms per section: {caught[5]} of 24 in the top 5, "
              f"{caught[10]} of 24 in the top 10, and the glossary file alone is {index_tokens:,} tokens "
              f"({100 * index_tokens // total}% of loading every file)."]
    out = d / "keyword-find.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m hces find")
    ap.add_argument("folder", type=Path, nargs="?")
    ap.add_argument("task", nargs="?")
    ap.add_argument("--top", type=int, default=TOP)
    ap.add_argument("--load", action="store_true", help="print the matched sections, not just pointers")
    ap.add_argument("--bench", action="store_true", help="measure on the stage 05 instruction questions")
    a = ap.parse_args(argv)
    if a.bench:
        print(bench(a.top))
        return 0
    if a.folder is None or a.task is None:
        ap.error("give a folder and a task, or --bench")
    if not a.folder.is_dir():
        raise SystemExit(f"{a.folder} is not a folder")
    hits = search(load(a.folder.resolve()), a.task, a.top)
    if not hits:
        print("No keyword match. Use the stage's Inputs table or the HCES gate.")
    for score, s in hits:
        if a.load:
            print(f"<!-- {s['id']} (score {score:.1f}) -->\n{s['body'].strip()}\n")
        else:
            print(f"{score:5.1f}  {s['id']}  ({s['tokens']} tokens)  {describe(s['body'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
