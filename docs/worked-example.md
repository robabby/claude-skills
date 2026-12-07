# Save a decision and pick it up later

North Pier is a fictional ferry timetable project. Use an empty project folder and follow the [Codex setup](installation.md#codex-cli) with `./memory` as its memory folder.

## 1. Save the decision

Invoke `remember` with this prompt.

```text
Remember this decision for North Pier, our fictional ferry timetable project. The dock display loads a local JSON timetable snapshot every morning because dock Wi-Fi drops during boarding.
```

Open the Markdown file at the path the agent returns. It should be in `memory/Strategic/`, with both the daily snapshot decision and the Wi-Fi rationale.

## 2. Retrieve the source in a new session

Start a fresh session in the same project and invoke `recall` with this prompt.

```text
Why did North Pier choose a local timetable snapshot? Give me the source note path.
```

The answer should cite the file from step 1 and explain why the display uses a local snapshot. You can open the path to check the source.

## 3. Hand off the open work

Invoke `pickup` with this update. You can use it in another fresh session.

```text
Write a copyable handoff for North Pier using the saved decision. The snapshot reader works in development. We still need to decide how long to keep the last good schedule. The next action is to add a test for a morning refresh with Wi-Fi turned off.
```

The handoff should fit in a single copyable block and carry forward the decision, the source, and the unfinished work. For example, if the note was saved on December 7, 2026, it could read as follows.

```text
Continue work on the North Pier ferry timetable display.

Decision
The display loads a local JSON timetable snapshot every morning because dock Wi-Fi drops during boarding.
Source
memory/Strategic/2026-12-07 - North Pier Timetable Snapshot.md

Current state
The snapshot reader works in development.
Open question
How long should the display keep the last good schedule?
Next action
Add a test for the morning refresh with Wi-Fi turned off.
```

Paste the block into the next session or share it with a teammate who can access the project.
