---
name: hydrate
description: Load current state, decisions, and recent Markdown memories and session logs from an Areas/AI vault at session start.
---

# Hydrate

Use the vault root specified in the request or named as the Agent Memory Skills vault in the project instructions. Resolve relative paths from the project root. Ask for the vault root if it is missing. Read local Markdown within that vault and skip symlinks within it.

Read `Areas/AI/Context/Current State.md` and `Areas/AI/Context/Decision Register.md` when present. Load a few relevant notes from `Areas/AI/Memory/` for a specific topic, or recent notes when no topic is given. Read the two or three most recent logs from `Areas/AI/Collaboration/Sessions/` when available.

Briefly confirm the key context, the notes and sessions loaded, and any unavailable sources. Keep the vault read-only.
