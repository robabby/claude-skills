---
name: vault-status
description: Show an Obsidian vault overview, recent file activity, and daily note status. Requires a compatible Obsidian MCP server.
---

# Vault Status

Use the Obsidian MCP tools for the intended vault. If the server is unavailable or points to a different vault, explain which connection is needed. Ask which vault to use when the choice is ambiguous.

- Use `obsidian_list_files_in_vault` for top-level entries and `obsidian_list_files_in_dir` for subdirectories or a requested folder.
- Use `obsidian_get_recent_changes` for recent activity, defaulting to the last seven days.
- Use `obsidian_get_periodic_note` with `period: daily` for today's note status.

Summarize structure, verified file counts, recent changes, and daily note status. Label partial counts and unavailable data using what the tools actually returned. Keep this check read-only.
