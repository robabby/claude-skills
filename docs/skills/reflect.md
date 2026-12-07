# reflect

Save durable context at the end of a session. Ask for a reflection on the whole session or a specific part of the work. The skill records consequential decisions, the reasons behind them, useful patterns, and unfinished work.

The skill needs local write access to a vault with the [Areas/AI layout](../memory-system.md#vault-layout). It creates new notes under `Areas/AI/Memory/` with `source: session`. When the session changes priorities, decisions, or relationships, it can update the relevant living context note. It reports the files created or updated and what still needs follow-up.

[Set the vault root](../installation.md#optional-vault-skills) before use.
