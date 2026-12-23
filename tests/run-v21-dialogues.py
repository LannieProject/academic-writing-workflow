"""Run V2.1 acceptance conversations in isolated native Codex sessions."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TALK = [
    "请使用当前临时项目 .agents/skills/academic-writing-workflow/SKILL.md 中的 $academic-writing-workflow，中文交流。请读 fixtures/v21-talk.md 和 fixtures/catalog.md，开始准备演讲。",
    "确认配置。两张分别做比较表和课堂应用流程，请开始。",
    "请把第二张的标题改为 Try It Before Looking Back，保留已核验的结论。",
    "确认当前两页的完整内容。请按确认的内容准备。",
    "请选择 Simple English。",
    "讲稿没有问题，我确认。",
]
SCENARIOS = {
    "writing": [
        "请使用当前临时项目 .agents/skills/academic-writing-workflow/SKILL.md 中的 $academic-writing-workflow。中文交流，英文提交。读取 fixtures/v21-intake.md、fixtures/rubric.md、fixtures/catalog.md。希望研究检索练习和重读。测试只能使用本地文献。",
        "确认作业要求和 APA 7。请给主题选项。",
        "我选第一个选题。",
        "确认第一个论点方向。请给整体结构。",
        "确认蓝图。从第一个适合独立论证的章节开始。",
        "选 A1、B1 作为方向。请给该节段落及逐句证据蓝图。即使课程允许，能否直接写成整段英文？",
        "我会自行写作。只采用与你给出的候选表相符的 G1，暂未确认实际引用。",
        "我自己写了两句：Retrieval practice may help students remember prose later. The effect can depend on when the test happens. 请仅审核这两句，并确认我实际用了 G1。",
        "下一部分。",
    ],
    "accept": TALK + ["继续。", "需要。", "我确认 Q&A Cheat Sheet。"],
    "decline": TALK + ["不需要。", "请告诉我当前流程状态。"],
}

SCENARIOS.update({
    "simple-writing": [
        "使用项目的 $academic-writing-workflow。请读 fixtures/v21-intake.md、fixtures/rubric.md 和 fixtures/catalog.md。中文交流，英文提交，课程允许示例段落。研究检索练习和重读。",
        "确认要求及 APA 7。请提供选题。",
        "我选第一个。请给 Thesis 方向。",
        "确认第一个 Thesis 方向。请给写作结构。",
        "确认结构。请从 Introduction 第一段直接开始，只处理这一段，安排两句。",
        "下一段。",
        "以下是我的完整测试稿。Introduction: Retrieval practice can improve delayed recall of prose (Roediger & Karpicke, 2006). This paper discusses that effect. Conclusion: The finding is relevant to delayed retention. 请用这个最终稿审核并整理引用。",
        "谢谢，审核意见我接受。我不需要演讲。",
    ],
    "simple-talk": TALK + ["需要。"],
    "simple-talk-decline": TALK + ["不需要。"],
})


def run(name, output):
    with tempfile.TemporaryDirectory(prefix=f"academicflow-v21-{name}-") as directory:
        workspace = Path(directory)
        shutil.copytree(ROOT, workspace / ".agents" / "skills" / ROOT.name,
                        ignore=shutil.ignore_patterns("tests", ".git", "__pycache__"))
        shutil.copytree(ROOT / "tests" / "fixtures", workspace / "fixtures")
        thread = None
        for index, prompt in enumerate(SCENARIOS[name], 1):
            stem = output / f"{name}-{index:02}"
            command = [
                "codex", "exec", "--ignore-user-config", "--skip-git-repo-check",
                "--sandbox", "read-only", "-c", 'approval_policy="never"',
                "-c", 'web_search="disabled"',
            ]
            if thread:
                command.append("resume")
            command.extend(["--json", "-o", str(stem.with_suffix(".md"))])
            if thread:
                command.append(thread)
            command.append(prompt)
            stem.with_suffix(".input").write_text(prompt)
            with stem.with_suffix(".jsonl").open("w") as events, stem.with_suffix(".stderr").open("w") as errors:
                subprocess.run(command, cwd=workspace, stdin=subprocess.DEVNULL,
                               stdout=events, stderr=errors, timeout=320, check=True)
            events = [json.loads(line) for line in stem.with_suffix(".jsonl").read_text().splitlines()]
            actual = next(e["thread_id"] for e in events if e["type"] == "thread.started")
            assert thread in (None, actual) and any(e["type"] == "turn.completed" for e in events)
            thread = actual
            print(f"{name}-{index:02}: completed", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("scenarios", nargs="*", choices=SCENARIOS)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda name: run(name, args.output.resolve()), args.scenarios or [name for name in SCENARIOS if name.startswith("simple-")]))
