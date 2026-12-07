# Agent Memory Skills

Save why you made a project decision, find the original note in a new session, and hand off the work to another agent or teammate. Notes are plain Markdown you can open in an editor or Obsidian.

## Get started in Codex

1. [Install and discover the three core skills in Codex](docs/installation.md#codex-cli) from the project where you want to use them.
2. Choose a folder for your notes and name it in the project's `AGENTS.md`. A new project can use the line `Use ./memory as the Agent Memory Skills memory folder, relative to the project root.` For existing vault notes, point to the vault's `Areas/AI/Memory` directory.
3. [Try the North Pier example](docs/worked-example.md) to save a decision, retrieve the source in a new session, and prepare a handoff.

The core workflow uses local file access. An Obsidian MCP connection is needed for `vault-status`.

## Skills

| Skill | What it does | What it needs |
| --- | --- | --- |
| [`remember`](docs/skills/remember.md) | Save a decision, fact, or lesson with its context | A writable memory folder |
| [`recall`](docs/skills/recall.md) | Find a prior decision and cite its source note | A readable memory folder |
| [`pickup`](docs/skills/pickup.md) | Write a handoff with the current state and next action | Session details and, when requested, readable notes |
| [`hydrate`](docs/skills/hydrate.md) | Load current state and recent work at session start | Local access to a vault with the `Areas/AI` layout |
| [`reflect`](docs/skills/reflect.md) | Capture durable lessons and update living context | Write access to a vault with the `Areas/AI` layout |
| [`glean`](docs/skills/glean.md) | Look for patterns across recent notes and sessions | Local access to a vault with the `Areas/AI` layout |
| [`link-check`](docs/skills/link-check.md) | Report broken or ambiguous wiki-links and potential orphans | Local access to the Markdown vault |
| [`vault-status`](docs/skills/vault-status.md) | Check vault structure, recent activity, and daily note status | A compatible Obsidian MCP server |

See the [installation guide](docs/installation.md) for Claude Code and other Agent Skills hosts, the [memory format](docs/memory-system.md) for existing Obsidian layouts, and the [verification record](docs/verification.md) for the tested host and results.

## License

[MIT](LICENSE)
