---
name: link-check
description: Check Obsidian-style wiki-links in a Markdown vault for broken or ambiguous targets and find notes with no incoming links.
---

# Link Check

Use the vault root specified in the request or named as the Agent Memory Skills vault in the project instructions. Resolve relative paths from the project root. Ask for the vault root if it is missing. Use local files within that vault and skip symlinks within it.

Find wiki-links in Markdown notes and resolve each target against the files in scope. Recognize aliases and heading or block fragments when checking the target file. Report absent targets, ambiguous matches, and notes with no incoming links. Exclude expected orphans such as instruction files, templates, and indexes.

Respect any requested folder or filter (`--broken-only` or `--orphans-only`). State the scan scope so readers can interpret the counts and any potential orphans. Include source paths for broken or ambiguous links. Keep the vault read-only.
