---
name: remember
description: Save a project decision, fact, or lesson as a Markdown memory for a later session. Use when the user asks to record something for future work.
---

# Remember

Use the memory folder specified in the request or named as the Agent Memory Skills folder in the project instructions. Resolve a relative path from the project root. If the folder or the content to save is unclear, ask before writing.

Save the decision, fact, or lesson in the user's terms. Include the stated rationale and cite any sources supplied for this memory. Keep the note grounded in the details the user asked to save. Distinguish proposals from accepted decisions and leave unstated reasons open.

Use today's date in a plain `YYYY-MM-DD - Brief Title.md` filename. Choose the matching subfolder inside the selected memory folder.

- `Episodic/` for events or experiences
- `Semantic/` for facts
- `Procedural/` for methods
- `Strategic/` for decisions or plans

Keep the resolved destination inside the selected folder, including when creating a missing subfolder. Skip symlinks inside the folder. Create the note using a no-overwrite operation. On a filename collision, try a numbered sibling such as `YYYY-MM-DD - Brief Title - 2.md`. Report any boundary or access problem before claiming the note was saved.

Keep the note in Markdown and use the existing frontmatter fields shown below.

```markdown
---
created: YYYY-MM-DD
type: strategic
importance: 0.8
concepts: [project name, decision keywords]
source: explicit
---

# Brief Title

The decision, fact, or lesson.

## Context

The available rationale and relevant sources.
```

Choose a `type` that matches the subfolder, an `importance` from 0 to 1, and concepts that someone would search for. Confirm the exact path of the created note.
