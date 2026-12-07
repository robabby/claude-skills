# vault-status

Check an Obsidian vault's structure, recent file activity, and daily note status. You can name a folder to focus the listing.

Connect an Obsidian MCP server to the intended vault. The skill uses these tools.

- `obsidian_list_files_in_vault` and `obsidian_list_files_in_dir` for directory listings
- `obsidian_get_recent_changes` for activity over the last seven days
- `obsidian_get_periodic_note` for the current daily note

One compatible implementation is [`mcp-obsidian`](https://github.com/MarkusPfundstein/mcp-obsidian), which uses the Obsidian Local REST API community plugin. Follow the server's setup instructions and check which tools your host can access. The report states when a count is partial or when an activity or daily note check is unavailable.
