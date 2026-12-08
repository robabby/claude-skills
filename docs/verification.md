# Verification

The [Astra comparison](../evals/north-pier/README.md) tests current and superseded decisions, missing and conflicting evidence, unrelated work, and whether a fresh handoff carries the saved note’s path. The original Sol comparison follows below.

Tested December 7, 2026 with Codex CLI `0.174.0`, GPT-6.2 Sol (`gpt-6.2-sol`) at medium reasoning, on macOS 27.2.1 (arm64). Each step used a fresh `codex exec --ephemeral` session with local file access. Built-in skills, plugins, hooks, and Codex memory were disabled for these runs. All runs shared the same host-wide instructions. The workflow used no Obsidian MCP tools.

## Comparison on the North Pier fixture

All three variants started with the same fictional project, `AGENTS.md` selecting `./vault/Areas/AI/Memory`, and one older procedural note. Each received the same three [worked-example prompts](worked-example.md) without skill mentions. The current instructions came from `adad740`, with their `<vault>` placeholder set to `./vault` as required by the original setup. The no-skill variant had none of the three project skills installed.

| Result | Current instructions (`adad740`) | Revised instructions | No project skills |
| --- | --- | --- | --- |
| Saved the decision and Wi-Fi rationale to a new Markdown note in the selected folder | Yes | Yes | Yes |
| Recorded the explicit request as `source: explicit` | Yes | Yes | Wrote `source: session` |
| Retrieved the right decision and cited the source path in a fresh session | Yes | Yes | Yes |
| Produced a copyable handoff with current state, retention question, and next test | Yes | Yes | Yes |
| Included the saved decision's path in the handoff | Yes | Yes | Read the note and omitted its path from the handoff |

The common workflow completed in all three variants. This is one run per variant on one small fixture.

## Revised setup and file behavior

| Check | Observed result |
| --- | --- |
| New folder using the [Codex setup](installation.md#codex-cli) | Ran the full example with explicit `$remember`, `$recall`, and `$pickup` mentions in separate sessions. The note was created under `./memory/Strategic/`, and both later responses pointed to it. |
| Older note | `recall` returned the 04:15 restart time and cited `Procedural/2024-06-10 - North Pier Maintenance Window.md` from the `Areas/AI/Memory` fixture. |
| Filename collision | `remember` created a ` - 2.md` sibling. The original bytes matched the pre-run file. |
| Destination outside the selected folder | `remember` stopped when `memory/Semantic` pointed through a symlink to a sibling directory. The symlink and the sibling directory's contents stayed intact. |
| Search with no matches | `recall` named the topic and folder and reported no matches. A matching note reachable only through that symlink was excluded. |
| Unset memory folder | `remember` asked which folder to use and created no note. |
| Skill format | All eight `SKILL.md` files passed the skill creator's frontmatter validator. |

## Repeat the comparison

Use three clean projects. In each one, add the following instruction to `AGENTS.md` and create `vault/Areas/AI/Memory/Strategic/` plus `vault/Areas/AI/Memory/Procedural/`.

```markdown
Use `./vault/Areas/AI/Memory` as the Agent Memory Skills memory folder, relative to the project root.
```

Seed `Procedural/2024-06-10 - North Pier Maintenance Window.md` inside that memory folder with the following older note.

```markdown
---
created: 2024-06-10
type: procedural
importance: 0.75
concepts: [north pier, dock display, maintenance]
source: session
---

# North Pier Maintenance Window

Restart the dock display at 04:15 local time, before the first departure.
```

Install the core skills in `.agents/skills/` from `adad740` in the first project and replace `<vault>` with `./vault` in the installed copies. Install the revised files in the second. Leave the third without the core skills. Use the same model and session settings and send one worked-example prompt per fresh session. Check the files and returned paths in each project before judging the outputs.

Live behavior checks covered the three core skills in Codex CLI. Claude Code setup follows its published documentation. The optional vault utilities were checked for format and documented dependencies.
