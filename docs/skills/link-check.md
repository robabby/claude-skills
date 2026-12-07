# link-check

Check `[[wiki-links]]` in a Markdown vault using local file access. The report lists broken and ambiguous targets with their source paths, and notes that appear to have no incoming links.

[Set the vault root](../installation.md#optional-vault-skills) and choose what to check. You can name a subfolder, or use `--broken-only` or `--orphans-only` to focus the report. The scan scope matters when interpreting possible orphans. Templates, instructions, and indexes can be expected orphans.

Use [vault-status](vault-status.md) for a vault activity overview.
