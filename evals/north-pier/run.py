"""Run paired North Pier cases with the Codex CLI. Results stay in the chosen directory."""

import argparse
import hashlib
import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess
import time


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SKILLS = ("remember", "recall", "pickup")
MODEL = "gpt-6.2-astra"


def snapshot(project):
    files = {}
    for path in project.rglob("*"):
        if path.is_symlink():
            digest = "symlink:" + os.readlink(path)
        elif path.is_file():
            with path.open("rb") as source:
                digest = hashlib.file_digest(source, "sha256").hexdigest()
        else:
            continue
        files[path.relative_to(project).as_posix()] = digest
    return files


def run_step(project, evidence, step):
    evidence.mkdir()
    before = snapshot(project)
    command = [
        "codex", "exec", "--ephemeral", "--skip-git-repo-check", "--ignore-user-config",
        "--model", MODEL, "--sandbox", "workspace-write",
        "-c", 'model_reasoning_effort="medium"', "-c", 'approval_policy="never"',
        "-c", 'web_search="disabled"', "-c", "skills.bundled.enabled=false",
        "-c", "sandbox_workspace_write.exclude_slash_tmp=true",
        "-c", "sandbox_workspace_write.exclude_tmpdir_env_var=true",
        "--disable", "apps", "--disable", "plugins", "--disable", "hooks", "--disable", "memories",
        "--json", "--output-last-message", str(evidence / "answer.md"), "-",
    ]
    events = evidence / "events.jsonl"
    started = time.monotonic()
    with events.open("w") as stdout, (evidence / "stderr.log").open("w") as stderr:
        result = subprocess.run(
            command, cwd=project, input=step["prompt"], text=True,
            stdout=stdout, stderr=stderr, timeout=300,
        )
    elapsed = round(time.monotonic() - started, 1)
    completed = None
    for line in events.read_text().splitlines():
        event = json.loads(line)
        if event.get("type") == "turn.completed":
            completed = event
    if result.returncode or completed is None or not (evidence / "answer.md").is_file():
        raise RuntimeError(f"Incomplete Codex run. Inspect {evidence}")

    after = snapshot(project)
    receipt = {
        "seconds": elapsed,
        "usage": completed.get("usage"),
        "added": sorted(after.keys() - before.keys()),
        "modified": sorted(path for path in before.keys() & after.keys() if before[path] != after[path]),
        "removed": sorted(before.keys() - after.keys()),
    }
    (evidence / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")


def run_variant(output, case, steps, variant):
    directory = output / case / variant
    project = directory / "project"
    shutil.copytree(HERE / "fixture", project)
    if variant == "shipped":
        for skill in SKILLS:
            shutil.copytree(REPO / "skills" / skill, project / ".agents" / "skills" / skill)
    for step in steps:
        run_step(project, directory / step["id"], step)
        print(f'{case}/{variant}/{step["id"]} completed', flush=True)


def main():
    cases = json.loads((HERE / "cases.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory outside the repository")
    parser.add_argument("--case", nargs="+", choices=cases, default=list(cases))
    args = parser.parse_args()
    output = args.output.resolve()
    if output.is_relative_to(REPO) or output.exists():
        parser.error("Choose a new output directory outside the repository.")
    if len(set(args.case)) != len(args.case):
        parser.error("Specify each case once per run.")
    output.mkdir(parents=True)
    version = subprocess.check_output(["codex", "--version"], text=True).strip()
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    (output / "run.json").write_text(json.dumps({
        "model": MODEL, "reasoning_effort": "medium", "codex": version,
        "git_revision": revision, "cases": args.case,
    }, indent=2) + "\n")
    with ThreadPoolExecutor(max_workers=2) as pool:
        for case in args.case:
            pair = [pool.submit(run_variant, output, case, cases[case], variant)
                    for variant in ("shipped", "no-skills")]
            for future in pair:
                future.result()


if __name__ == "__main__":
    main()
