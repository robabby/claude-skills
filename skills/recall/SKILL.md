---
name: recall
description: Retrieve saved decisions, facts, or lessons from a project's Markdown memory folder. Use when the user asks what was remembered, why a prior choice was made, or where to find the source note.
---

# Recall

Use the memory folder specified in the request or named as the Agent Memory Skills folder in the project instructions. Resolve a relative path from the project root. Ask for the missing folder or search topic if either is unclear.

Search Markdown files recursively in the selected folder, including the `Episodic`, `Semantic`, `Procedural`, and `Strategic` subfolders in existing `Areas/AI/Memory` folders. Keep reads inside the selected folder and skip symlinks within it. Search filenames, note text, and `concepts` when present. Try distinctive terms or close variants if the full phrase gives no useful matches. Respect any type filter or limit the user requests.

Read the relevant source notes before answering. Give the answer and the exact file path for each supporting note. Distinguish what the note says from inference, and say when notes disagree or describe different points in time.

If a successful search finds no relevant notes, report the topic and folder searched. If access failed, name the affected path and what you could verify. Keep the folder read-only.
