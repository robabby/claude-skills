# Installation

Download this repository using the **Code** menu on GitHub or clone it with Git. The skills use the [Agent Skills format](https://agentskills.io/specification).

## Codex CLI

From the project where you want the skills to run, copy the three folders into `.agents/skills/`. Replace the sample checkout path below with the location you downloaded. Review any existing skills with the same names before copying.

```sh
skills_checkout=/path/to/downloaded/agent-memory-skills
mkdir -p .agents/skills memory
cp -R "$skills_checkout/skills/remember" "$skills_checkout/skills/recall" \
  "$skills_checkout/skills/pickup" .agents/skills/
```

For the new `memory/` folder, add this line to `AGENTS.md` in the project root. Create the file if needed.

```markdown
Use `./memory` as the Agent Memory Skills memory folder, relative to the project root.
```

For an existing vault, set the folder to its `Areas/AI/Memory` path, such as `/path/to/Your Vault/Areas/AI/Memory`. You can also name a different folder in an individual request. The agent needs permission to read that folder, and `remember` needs permission to create files there. If Codex's sandbox excludes an external folder, launch with `codex --add-dir "/path/to/Your Vault/Areas/AI/Memory"` after choosing to grant access.

Start `codex` from the project root. Type `$` or run `/skills` to see the installed skills. Use `$remember` followed by the content to save, `$recall` followed by a topic, and `$pickup` when you want a handoff. If a skill is missing, check for `.agents/skills/<name>/SKILL.md` in the project and restart Codex. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

Continue with the [worked example](worked-example.md).

## Claude Code and other hosts

For Claude Code, copy the same skill folders into `.claude/skills/` and place the memory-folder instruction in the project's `CLAUDE.md`. Start in that project and use `/remember`, `/recall`, or `/pickup`. [Claude Code skill discovery](https://code.claude.com/docs/en/skills)

For another Agent Skills host, use its skill installation location and project instructions, or supply the memory folder with the request. The host needs local file access. The [verification record](verification.md) covers Codex CLI.

## Optional vault skills

Copy the optional skill folders you need to your host's skill directory. For `hydrate`, `reflect`, `glean`, and `link-check`, specify the vault root in a request or add a project instruction such as `Use ./vault as the Agent Memory Skills vault, relative to the project root.` `hydrate`, `reflect`, and `glean` use the [Areas/AI layout](memory-system.md#vault-layout). `link-check` reads wiki-links from local Markdown in any vault layout.

`vault-status` needs an Obsidian MCP server pointed at the intended vault. See its [tool requirements](skills/vault-status.md) before installing it.
