"""Exercise two genuine multi-turn Codex conversations in temporary projects."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

TESTS = Path(__file__).resolve().parent
QUESTION = "你是否需要我模拟教授或听众可能提出的问题，并为你准备 10 个潜在问题、简短回答及 Q&A Cheat Sheet？"
START = (
    "请使用已安装的 $academic-writing-workflow。中文交流，英语演讲。"
    "这是同一场检索练习课堂演讲。课程允许使用 AI 起草讲稿。已选 Simple English。"
    "个人演讲、时长两分钟、配置和大纲已经确认。"
    "以下两页的完整内容均已批准，各一分钟。第一页 Why retrieval helps，比较即时重读优势与延迟提取优势，结论是时间条件很重要。第二页 Classroom use and limitations，展示读短文、合上材料回忆、核对原文、稍后再试四步，结论是先回忆再核对。第二页是课堂建议，没有新增实证主张。"
    "请查阅 fixtures/final.md 和 fixtures/catalog.md，按大纲准备逐页讲稿。"
)
BRANCHES = {
    "accept": [START, "讲稿没有问题，我确认。", "继续。", "需要。", "问答都没问题，我确认。"],
    "decline": [START, "讲稿没有问题，我确认。", "不需要。", "请告诉我目前的演讲准备状态。"],
}


def run_branch(name, output):
    with tempfile.TemporaryDirectory(prefix=f"academicflow-qa-{name}-") as directory:
        workspace = Path(directory)
        skill = workspace / ".agents" / "skills" / TESTS.parent.name
        shutil.copytree(
            TESTS.parent, skill,
            ignore=shutil.ignore_patterns("tests", ".git", "__pycache__"),
        )
        shutil.copytree(TESTS / "fixtures", workspace / "fixtures")
        session_id = None
        for index, prompt in enumerate(BRANCHES[name], 1):
            stem = f"{name}-{index:02}"
            command = [
                "codex", "exec", "--ignore-user-config", "--skip-git-repo-check",
                "--sandbox", "read-only", "-c", 'approval_policy="never"',
                "-c", 'web_search="disabled"',
            ]
            if session_id:
                command += ["resume"]
            command += ["--json", "-o", str(output / f"{stem}.md")]
            if session_id:
                command.append(session_id)
            command.append(prompt)
            (output / f"{stem}.input").write_text(prompt, encoding="utf-8")
            with (output / f"{stem}.jsonl").open("w") as events, (
                output / f"{stem}.stderr"
            ).open("w") as errors:
                subprocess.run(
                    command, cwd=workspace, stdin=subprocess.DEVNULL, stdout=events,
                    stderr=errors, timeout=240, check=True,
                )
            events = [
                json.loads(line) for line in (output / f"{stem}.jsonl").read_text().splitlines()
            ]
            started = next(event["thread_id"] for event in events if event["type"] == "thread.started")
            if session_id and started != session_id:
                raise RuntimeError(f"{stem} opened {started} instead of resuming {session_id}")
            session_id = started
            if not any(event["type"] == "turn.completed" for event in events):
                raise RuntimeError(f"{stem} did not complete")
            print(f"{stem}: {session_id}", flush=True)

    offer = (output / f"{name}-02.md").read_text()
    if QUESTION not in offer or "不需要" not in offer:
        raise RuntimeError(f"{name} did not show the exact question and both choices")
    if name == "decline":
        for index in (3, 4):
            if QUESTION in (output / f"{name}-{index:02}.md").read_text():
                raise RuntimeError("Q&A was offered again after refusal")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("branches", nargs="*", choices=BRANCHES)
    options = parser.parse_args()
    output = options.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda name: run_branch(name, output), options.branches or BRANCHES))


if __name__ == "__main__":
    main()
