# Markdown memories

`remember` saves notes in the memory folder you select. `recall` searches Markdown in that folder, and `pickup` can cite the same files in a handoff. You can open the notes in an editor or keep them in an Obsidian vault.

## Memory files

New notes use a `YYYY-MM-DD - Brief Title.md` filename in a subfolder for their type.

| Subfolder | What belongs there |
| --- | --- |
| `Episodic/` | Events and experiences |
| `Semantic/` | Facts and knowledge |
| `Procedural/` | Methods and processes |
| `Strategic/` | Decisions, plans, and approaches |

A note keeps the decision or lesson and the context behind it in one file.

```markdown
---
created: 2026-12-07
type: strategic
importance: 0.8
concepts: [North Pier, timetable, offline display]
source: explicit
---

# North Pier Timetable Snapshot

The dock display loads a local JSON timetable snapshot every morning.

## Context

Dock Wi-Fi drops during boarding.
```

`importance` ranges from 0 to 1. Use `concepts` for terms you might search for later. The `source` is `explicit` for a `remember` request and `session` for a `reflect` note. Include source references in the note when available. `recall` can also search older notes with partial or missing frontmatter.

## Vault layout

To use an existing Obsidian setup, select the vault's `Areas/AI/Memory` directory as the core memory folder. `recall` searches the existing typed subfolders as they are. The optional `hydrate`, `reflect`, and `glean` skills take the broader vault root so they can also access living context and session logs.

```text
Areas/AI/
├── Context/
│   ├── Current State.md
│   ├── Decision Register.md
│   └── Connections Map.md
├── Memory/
│   ├── Episodic/
│   ├── Semantic/
│   ├── Procedural/
│   └── Strategic/
└── Collaboration/
    └── Sessions/
```

`Current State.md` tracks priorities and blockers. `Decision Register.md` tracks open and settled decisions. `Connections Map.md` can capture relationships between ideas or projects. Session logs provide the history of what was done.

See the [installation guide](installation.md) to set the memory folder or vault root.
