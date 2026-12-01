# Bi-weekly skills audit

Run this procedure when entering the Knowledgebase workspace if the last completed audit in `HANDOFF.md` is 14 or more days old. Do not run it sooner unless requested.

1. Inventory your global agent skill folders (for example `~/.claude/skills`) and the active Claude/Codex skill registries.
2. Scan saved Claude sessions for actual `Skill` tool calls since the prior audit; report count and last-use date per global skill.
3. Compare the inventory with `skills/*/INDEX.md`, including `NOTICE.md` safety notes and cross-category links.
4. Write a dated draft report in `_inbox/`; do not move, install, or delete a skill without an explicit user decision.
5. Update `HANDOFF.md` with the audit date, evidence, and next due date.

This is an event-driven cadence rule, not a background scheduler: an agent evaluates it whenever it enters this workspace. Its location keeps the rule scoped to the skill library rather than adding it to global baseline context.
