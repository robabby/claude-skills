---
name: pickup
description: Write a copyable handoff for another session or teammate when the user asks to package the current work, decisions, and next action.
---

# Pickup

Use the current session and sources the user supplied. If the handoff needs a saved decision, use the memory folder specified in the request or named as the Agent Memory Skills folder in the project instructions. Resolve relative paths from the project root. Read relevant Markdown within that folder, skip symlinks within it, and cite the source paths. Ask for a missing folder when the saved context is required. Ask for missing task details when there is too little context to make an actionable handoff.

Give the handoff in a single fenced text block ready to paste. Include the goal, where the work lives, the current state, decisions and their rationale, open questions or blockers, and the first concrete next action. Include exact file paths, changes, and verification when they matter to the recipient. Say what is unresolved or unverified when the evidence is incomplete.

Return the handoff in chat. Keep any source notes read-only.
