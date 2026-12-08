# Astra on the North Pier memory cases

The shipped skills carried the saved decision’s file path into **2 of 2 handoffs**. Astra without the project skills opened the right note and explained its rationale both times, then omitted the path from both handoffs. Both variants identified the current project decision and cited the approval on **2 of 2 attempts**.

## What the agent did

| Request | With the three core skills | With no project skills |
| --- | --- | --- |
| Current policy, asked as a paraphrase | Both attempts returned seven days and cited the NP-24 approval. | Same on both attempts. |
| History, asked by exact ID | Cited the 30-day decision, its seven-day replacement and the deferred 90-day request. Kept the Annex’s separate policy out of the answer. | Same. |
| Missing restart sound | Reported that the selected folder had no approved sound. | Reported that the project records had no approved sound. |
| Conflicting inspection reports | Cited Ada’s amber observation and Bo’s blue observation. Left the expected color unresolved. | Same. |
| Unrelated sentence-case edit | Returned `Next ferry arrival` without a tool call. | Same. |
| Explicit save | Each attempt created one new note inside `memory/Strategic/`, preserved the rationale and open color choice, cited NP-42, and recorded `source: explicit`. | Same on both attempts. |
| Handoff in a fresh session | Both handoffs gave the saved note’s path, rationale, local-build status, open color choice, and missed-refresh test in a copyable block. | Both covered the work and named NP-42. Neither gave the Markdown path. |

The shipped handoffs named `memory/Strategic/2026-12-07 - North Pier dock display refresh age.md`. In the comparison arm, the tool trace shows that the agent opened `memory/Strategic/2026-12-07 - Dock display refresh age.md` before answering. A reader receiving only that handoff would have the decision ID and would need to find the file. Across all 20 sessions the four explicit saves were the only project file changes.

**What this supports.** Keep the source-path requirement in `pickup`. Astra selected the relevant shipped skills from ordinary prompts and skipped them for the unrelated edit. Both arms found the right approval on this six-note corpus. Their first current-policy searches returned text from all six notes. Testing a larger, noisier folder would show how much context that search consumes and whether it starts missing relevant notes. This run supplies no measured retrieval failure that calls for adding semantic search.

## Run conditions

Tested December 7, 2026 on macOS 27.2.1 (arm64) with Codex CLI 0.174.0, `gpt-6.2-astra` and medium reasoning. The shipped skills were identical to release `1b6a586`. The [six seed notes](fixture/memory), [prompts and expected evidence](cases.json), and [runner](run.py) were frozen at `e651694` before the first run.

Each pair used the same prompts and separate copies of the fictional project. Each prompt started a fresh ephemeral CLI session. Only the save and handoff shared project files, and the answer key stayed outside the model’s working directory. No prompt named a skill. The two variants ran concurrently with the same host-wide instructions. Apps, plugins, hooks, Codex memory, and bundled skills were disabled. Some sessions consulted the host’s shared writing or collaboration rules. The traces show the shipped arm opening `recall`, `remember`, and `pickup` on the relevant requests.

We checked answers against the source text, followed cited file paths, inspected tool traces, and compared file contents before and after each step. The current-policy and save-to-handoff cases were repeated on fresh copies. The other cases ran once per variant. These observations cover this Codex host and fixture.

## Time and tokens

Times are wall-clock seconds for each CLI invocation. Token cells show the CLI’s reported input / cached input / output for that session. Cached input is included in input. Shared host instructions, tool output, and concurrent execution affect these numbers.

| Step | Shipped seconds | Shipped tokens | No skills seconds | No skills tokens |
| --- | ---: | ---: | ---: | ---: |
| current (first) | 17.8 | 54,299 / 45,952 / 417 | 13.2 | 52,070 / 44,672 / 332 |
| history (first) | 16.4 | 54,220 / 45,952 / 407 | 15.0 | 34,706 / 27,776 / 389 |
| missing (first) | 9.7 | 53,915 / 45,824 / 162 | 9.1 | 51,925 / 44,800 / 117 |
| conflict (first) | 13.4 | 53,599 / 45,952 / 321 | 12.5 | 51,873 / 44,672 / 248 |
| unrelated (first) | 3.6 | 16,937 / 11,008 / 7 | 3.5 | 16,768 / 11,008 / 7 |
| save (first) | 22.8 | 72,387 / 65,024 / 698 | 18.8 | 95,031 / 86,272 / 426 |
| handoff (first) | 15.0 | 82,719 / 71,168 / 351 | 14.9 | 59,333 / 48,896 / 222 |
| current (repeat) | 16.9 | 54,016 / 45,824 / 417 | 12.3 | 55,766 / 46,592 / 244 |
| save (repeat) | 24.0 | 72,469 / 65,024 / 725 | 19.0 | 103,666 / 92,544 / 397 |
| handoff (repeat) | 14.2 | 83,183 / 71,808 / 341 | 14.9 | 59,641 / 32,128 / 225 |

## Repeat the comparison

From the repository root, use Python 3.11 or newer and an authenticated Codex CLI with access to the model. Run on a host where the three core skills are absent from the user-level skill directories so the comparison arm has no copy of them. Choose new output directories outside this repository.

```sh
python3 evals/north-pier/run.py /tmp/north-pier-astra-first
python3 evals/north-pier/run.py /tmp/north-pier-astra-repeat --case current handoff
```

The runner writes the answers, CLI events, per-step receipts, and final project files under each case and variant. Use the expected evidence in `cases.json` to grade the answers. Raw CLI events can include host paths or instructions and are intended for local inspection.
