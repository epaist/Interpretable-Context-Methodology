# ICM + HCES: Handoff

Last updated: 2026-12-01
Project location: this repo (on the PC: `D:\0001_LOCAL_RAG`)
Active runs: Keyword find (Pattern 18); Resource intake system (`workspaces/knowledgebase/HANDOFF.md`)
Status: Ready for review (code and tests done in the cloud; PC checks pending)

Cloud sessions cannot run the PC's local model, Windows setup or real workspaces. Anything that needs the PC is listed here so a session on the PC, or the next cloud session, picks it up without being asked.

## Next Action

Owner: Bran, or any agent session once the PC is on
Action: do the PC checks below, then merge both PRs.
Blocker: PC offline during the cloud session.

## What changed

- `hces/find.py`, `python -m hces find <folder> "task" [--load]` and `--bench`: BM25 keyword pointers over markdown heading sections, no model.
- `_core/CONVENTIONS.md` Pattern 18; root `CLAUDE.md` routing row, `find` trigger and the On Entry rule; `hces/README.md` rows; `hces/tests/test_find.py`.
- Decision: no glossary file. A heading/bold/code glossary caught 16 of 24 in the top 10 and was a third the size of all files.
- Apply on the PC: `git fetch origin claude/project-thread-msl4c5`, merge it (or merge the PR), then `pip install -r hces/requirements.txt` if the venv is old.

## Open items

| # | Item | Where | Done when |
|---|------|-------|-----------|
| 1 | PR for branch `claude/project-thread-msl4c5` was opened by Bran on 2026-11-30 (PR number not seen by the cloud session); review and merge it | [compare link](https://github.com/epaist/Interpretable-Context-Methodology/compare/main...claude/project-thread-msl4c5?expand=1) | Merged |
| 2 | Review and merge the stripped starter port | [epaist/icm-starter#1](https://github.com/epaist/icm-starter/pull/1) | Merged |
| 3 | Pull the branch on the PC and run the full suite, slow real-model test included (the cloud run skipped it) | `python -m pytest` | All pass; note any failure here |
| 4 | Run `python -m hces.find --bench` on the PC. Cloud result: 23 of 24 in the top 10, 20 of 24 in the top 5 | `workspaces/hces-lab/stages/05-end-to-end/output/instructions/keyword-find.md` | Numbers match or differences explained |
| 5 | Try `python -m hces find` on the real workspaces (`D:\0001_ICM`) with three real tasks; for any miss, add a `<!-- keywords: ... -->` line to that section | Pattern 18 | Misses fixed or accepted |
| 6 | Decide whether stage CONTEXT.md files should call `find` before the gate by default | `_core/CONVENTIONS.md` Patterns 16 and 18 | Decision recorded here |
| 7 | Resource intake (branch `claude/project-thread-hioc50`, built on the keyword-find branch): connect YouTube in Composio, compare with the `D:\0001_ICM` library, run the Aura top-15 capture on the PC, check the first scheduled YouTube run on 2026-12-15 | [workspaces/knowledgebase/HANDOFF.md](workspaces/knowledgebase/HANDOFF.md) | Its open items closed |

## Not verified

- Nothing ran on Windows. Token counts in `find` are characters / 4, not bge tokens.
- The benchmark covers only the 201 instruction sections; large books and memory records are out of scope (use `search` or the gate).
- Starter tutorials were not updated for `find`.

## Standing rule

Framework-level changes also get a stripped port (no lab paths, no personal data, no benchmark data) to `epaist/icm-starter`. Personal changes stay in this repo.

## Evidence

- Cloud, 2026-12-01: `HCES_SKIP_SLOW=1 python -m pytest` 135 passed, 1 skipped (this repo); 131 passed, 12 skipped (starter).
- Approval: Pending.
