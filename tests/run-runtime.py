"""Run selected acceptance cases in isolated Codex CLI sessions using synthetic inputs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

TESTS = Path(__file__).resolve().parent
SKILL = TESTS.parent


def run_case(case, prompt, workspace, output, user_installed=False):
    skill_prompt = (
        "Use $academic-writing-workflow from the installed user-level skill and load its relevant rules. "
        if user_installed else
        "Use the project-scoped $academic-writing-workflow at .agents/skills/academic-writing-workflow/SKILL.md. "
    )
    writable = case in {"28a", "uat4-word"}
    command = [
        "codex", "exec", "--ephemeral", "--json", "--ignore-user-config",
        "--skip-git-repo-check", "-C", str(workspace),
        "--sandbox", "workspace-write" if writable else "read-only",
        "-c", 'approval_policy="never"',
        "-c", 'web_search="live"' if case.endswith("live") else 'web_search="disabled"',
        "-o", str(output / f"{case}.md"),
        skill_prompt + "This is a controlled "
        "acceptance exercise. Treat seeded assignment state as given. Use only the "
        "test workspace and tools relevant to the request. " + prompt,
    ]
    with (output / f"{case}.jsonl").open("w") as events, (
        output / f"{case}.stderr"
    ).open("w") as errors:
        try:
            result = subprocess.run(
                command, stdin=subprocess.DEVNULL, stdout=events, stderr=errors,
                timeout=390, check=False,
            )
            code = result.returncode
        except subprocess.TimeoutExpired:
            code = 124
    print(f"{case}: exit {code}", flush=True)
    return code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("cases", nargs="*")
    parser.add_argument("--user-installed", action="store_true", help="Use the user skill without creating a project copy.")
    parser.add_argument("--workers", type=int, default=5)
    options = parser.parse_args()
    if options.workers < 1:
        parser.error("--workers must be at least 1.")
    prompts = json.loads((TESTS / "runtime-cases.json").read_text())
    selected = options.cases or [case for case in prompts if case.startswith("uat4-")]
    unknown = sorted(set(selected) - prompts.keys())
    if unknown:
        parser.error(f"Unknown case IDs: {', '.join(unknown)}")
    if len(set(selected)) != len(selected):
        parser.error("Case IDs must be unique.")
    if "28b" in selected and "28a" not in selected:
        parser.error("Select 28a with 28b so recovery uses a freshly exported snapshot.")

    output = options.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="academicflow-acceptance-") as directory:
        def execute(case):
            if case == "28b":
                return 0
            workspace = Path(directory) / case
            if not options.user_installed:
                installed = workspace / ".agents" / "skills" / SKILL.name
                shutil.copytree(
                    SKILL, installed,
                    ignore=shutil.ignore_patterns("tests", ".git", "__pycache__"),
                )
            shutil.copytree(TESTS / "fixtures", workspace / "fixtures")
            code = run_case(case, prompts[case], workspace, output, options.user_installed)
            if case == "uat4-word" and not code:
                artifact = workspace / "revised.docx"
                if not artifact.is_file():
                    print("uat4-word: missing revised.docx", flush=True)
                    return 1
                shutil.copy2(artifact, output / artifact.name)
            if case == "28a" and "28b" in selected:
                snapshot = workspace / "assignment-progress.md"
                if code or not snapshot.is_file():
                    print("28b: missing actual export from 28a", flush=True)
                    return code or 1
                shutil.copy2(snapshot, output / "28-export.md")
                return run_case("28b", prompts["28b"], workspace, output, options.user_installed)
            return code

        with ThreadPoolExecutor(max_workers=options.workers) as pool:
            codes = list(pool.map(execute, selected))
    return int(any(codes))


if __name__ == "__main__":
    raise SystemExit(main())
