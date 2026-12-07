---
name: reflect
description: Capture durable decisions, lessons, and open work from a session in an Areas/AI vault when the user asks for a session reflection.
---

# Reflect

Use the vault root specified in the request or named as the Agent Memory Skills vault in the project instructions. Resolve relative paths from the project root. Ask for the vault root if it is missing. Keep local file access within that vault and skip symlinks within it.

Review the session and any focus named by the user. Capture durable decisions and their reasons, useful patterns, and unfinished work. Prefer context someone would need in a fresh session.

Create Markdown notes under `Areas/AI/Memory/` in `Episodic/` for events, `Semantic/` for facts, `Procedural/` for methods, or `Strategic/` for plans and decisions. Use `YYYY-MM-DD - Brief Title.md` and the existing frontmatter fields `created`, `type`, `importance` (0 to 1), `concepts`, and `source: session`. Include a title and the available rationale. Use a no-overwrite operation and choose a numbered sibling when the filename is taken.

If the session changed the information in an existing living context document, update the relevant `Areas/AI/Context/` note while preserving its other material. Use `Current State.md` for priorities and blockers, `Decision Register.md` for decisions, and `Connections Map.md` for new connections. If keeping a session log, use the existing format in `Areas/AI/Collaboration/Sessions/` and link to the notes.

Report the notes created, any living context updated, and follow-ups still open.
