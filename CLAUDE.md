# Agent Memory Skills

This repository contains Agent Skills for saving Markdown memories, retrieving source notes, handing off work, and maintaining an Obsidian vault.

- `skills/<name>/SKILL.md` contains the agent instructions in the standard Agent Skills format.
- `docs/skills/` contains the usage guides.
- `docs/installation.md` contains host-specific discovery and invocation instructions.

The core skills (`remember`, `recall`, and `pickup`) use the Markdown memory folder selected by the user, which can be an existing `Areas/AI/Memory` directory. The optional vault skills use the vault root or a configured Obsidian MCP connection. See [the memory format](docs/memory-system.md) for the note and vault layouts.

When changing a skill, keep its guide and any affected setup steps aligned. Use the [worked example](docs/worked-example.md) and [verification record](docs/verification.md) to check the core workflow.
