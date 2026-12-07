---
name: glean
description: Look for recurring patterns or connections across recent Markdown memories, session logs, and the current conversation in an Areas/AI vault.
---

# Glean

Use the vault root specified in the request or named as the Agent Memory Skills vault in the project instructions. Resolve relative paths from the project root. Ask for the vault root if it is missing. Read local Markdown within that vault and skip symlinks within it.

Read recent notes in `Areas/AI/Memory/` and logs in `Areas/AI/Collaboration/Sessions/`. Use the current conversation and, when useful, `Areas/AI/Context/Current State.md`. Focus on the topic the user names, if any.

Share any patterns that the sources support in freeform prose. Point to relevant notes and flag tentative connections. If nothing stands out, say so. Keep the vault read-only.
