# AcademicFlow AI V2.0

[English](#english) · [简体中文](#简体中文)

## English

### Overview

AcademicFlow AI is an installable Agent Skill that helps students turn assignment requirements into a research and writing plan, a reviewed submission candidate, and an optional classroom presentation.

### Features

- Rubric-driven planning and natural-language approval gates.
- Multilingual assistance with separate explanations for formal deliverables.
- Balanced, verified literature research and section-by-section writing support.
- Citation formatting in the specified style, reference reconciliation and final document review.
- Individual and group presentation configuration, detailed text outlines, slide-by-slide scripts and optional Q&A preparation.
- Progress export and recovery, technical assignment routing and standalone modules.

### Workflow

Confirm languages and assignment interpretation → choose a topic and thesis → approve the blueprint → research, select evidence and review each section → reconcile references → review the final upload → if a presentation is needed, confirm its configuration, approve the slide outline and script, then either skip Q&A or approve the requested Q&A Cheat Sheet to finish. Fixed-topic and technical work follow adapted paths.

After script approval, the skill asks whether you want ten practice questions, brief answers and a Q&A Cheat Sheet. It waits for your choice. If you decline, the presentation ends with the approved script.

### Installation

The package follows the [Agent Skills specification](https://agentskills.io/specification). The documented local target is [Codex desktop, CLI and IDE](https://learn.chatgpt.com/docs/build-skills). See [the validation report](tests/validation-report.md) for actual coverage. Other hosts require their own installation and runtime checks.

1. Get the source from [GitHub](https://github.com/LannieProject/academic-writing-workflow). To pin the beta, run `git clone --branch v2.0.0-beta.1 https://github.com/LannieProject/academic-writing-workflow.git` in a staging folder.
2. Copy `SKILL.md`, `references/` and `templates/` together into `~/.agents/skills/academic-writing-workflow/` for personal use or `.agents/skills/academic-writing-workflow/` at the root of the intended Codex project.
3. Check the picker for `academic-writing-workflow` or type `$academic-writing-workflow` in a new chat. If absent, check for an extra nesting layer and restart Codex. The expected path ends in `skills/academic-writing-workflow/SKILL.md`.
4. To update, back up your edits and replace the old installed folder with a fresh copy of the complete package. Copying the new files over the old folder can leave obsolete modules installed. To uninstall, remove that copy or disable the skill in Codex. Keep assignment files and snapshots outside the installed folder.

**One-prompt installation**

> Install AcademicFlow AI from https://github.com/LannieProject/academic-writing-workflow at tag v2.0.0-beta.1. Check this host’s official Agent Skills installation instructions. In Codex, install SKILL.md, references/ and templates/ together under ~/.agents/skills/academic-writing-workflow/ or the target project’s .agents/skills/academic-writing-workflow/. Preserve the folder name and relative paths. Ask before replacing an existing installation or editing configuration. Verify skill discovery in a new session and show how to invoke it. If installation is blocked, report the blocker and give the host’s manual steps.

### Usage examples

> Use $academic-writing-workflow to analyze these assignment instructions and rubric. Discuss in Chinese and use English for the assignment.

Confirm the extracted rubric and citation style, pick one of six topics, choose a thesis direction and approve the blueprint. “Start with Part 1” opens that section. For argumentative sections expect 8–10 arguments in each direction, a search target of ten verified sources in each direction, evidence mapping and synthesis, and suggested combinations. Select arguments and sources before drafting. Continue by section, reconcile citations, then upload the complete paper for review.

Other requests include “Format these citations in APA 7,” “Next subproblem,” “Export assignment-progress.md,” and “I have four minutes for Recommendations in our group presentation.” See [examples](examples/workflows.md) and [acceptance scenarios](tests/acceptance.md).

### Limitations

Literature search depends on host web tools and public or licensed source access. Paywalls, missing full text and incomplete indexes can limit what can be verified. File parsing depends on the available readers. Scanned PDFs may need OCR, and tables, equations or layout can require manual review. Runtime acceptance was exercised in Codex CLI using Markdown fixtures. Desktop, IDE and other Agent Skills hosts may differ in discovery, parsing, or tool support. Offline research returns search plans and works from supplied evidence. Presentation deliverables are copy-ready text. You assemble the deck in PowerPoint, Canva or another presentation tool. Retain sources and progress exports yourself for cross-chat recovery. Use only assistance allowed by the course and review all material before submitting.

## 简体中文

### 项目介绍

AcademicFlow AI 是可安装的学术写作与课堂演讲 Agent Skill。它以作业要求和 Rubric 为依据，并由你确认关键学术决定。

### 功能

- 拆解评分标准，推荐选题，确定论点和结构。
- 支持中文讨论和英文提交，正式内容与解释分开。
- 逐节核验正反文献、梳理论证、整理引用，并核对全文。
- 支持个人与小组演讲配置、详细幻灯片文字大纲和逐页讲稿。可选的 Q&A 准备提供十个问题、简短回答和 Q&A Cheat Sheet。
- 支持技术题逐问推进、仅调用单个模块，以及导出和恢复进度。

### 工作流程

确认语言和作业要求 → 选择题目和论点 → 确认结构 → 逐节研究、选用证据和审核 → 核对参考文献 → 上传最终全文 → 如需演讲，确认演讲配置、幻灯片大纲和讲稿，讲稿确认后，技能会主动询问是否准备 Q&A，并等待你选择「需要」或「不需要」。选择「需要」后才会生成十个问题、简短回答和 Q&A Cheat Sheet，确认后结束。选择「不需要」则直接结束。固定主题和技术作业采用适用流程。

### 安装

本技能采用 [Agent Skills 规范](https://agentskills.io/specification)。本地安装路径依据 [Codex 官方文档](https://learn.chatgpt.com/docs/build-skills)。实际验证范围见 [验证报告](tests/validation-report.md)。

1. 从 [GitHub 仓库](https://github.com/LannieProject/academic-writing-workflow) 获取源码。要固定使用这个 Beta 版本，可在临时目录运行 `git clone --branch v2.0.0-beta.1 https://github.com/LannieProject/academic-writing-workflow.git`。
2. 将 `SKILL.md`、`references/` 和 `templates/` 一起复制到 `~/.agents/skills/academic-writing-workflow/` 供个人使用，或复制到目标项目根目录的 `.agents/skills/academic-writing-workflow/`。
3. 在新会话输入 `$academic-writing-workflow` 或从技能选择器选择。如果未显示，请确认目录没有重复嵌套，再重启 Codex。
4. 更新时先备份自己修改过的文件，再用完整新版替换原安装目录。逐文件覆盖可能留下已移除的模块。卸载时移除该副本或禁用技能。作业文件及进度快照请单独保存。

**一键安装提示词**

> 请从 https://github.com/LannieProject/academic-writing-workflow 获取 v2.0.0-beta.1 并安装 AcademicFlow AI。先核对当前平台的 Agent Skills 官方安装规则。若是 Codex，将 SKILL.md、references/ 和 templates/ 一起安装到 ~/.agents/skills/academic-writing-workflow/ 或目标项目的 .agents/skills/academic-writing-workflow/，保留目录名和相对路径。覆盖现有安装或修改配置前先征求同意。在新会话验证是否识别并说明启动方式。如受限，请报告具体障碍并给出平台官方手动安装步骤。

### 使用示例

> 请用 $academic-writing-workflow 分析这份作业要求和评分表。用中文交流，英文提交。

确认分析和引用格式后，选择六个选题中的一个，再确认论点与写作结构。说「从第一个点开始」，每个适用论证章节默认提供正反各 8–10 个论点，并以正反各十篇可靠文献为检索目标。选定论点和来源后继续。也可直接说「帮我整理 APA」「下一问」「导出进度」或「我在小组演讲中负责四分钟的建议部分」。可参阅[示例](examples/workflows.md)。

### 限制

演讲交付物为可复制的文字，由你复制到 PowerPoint、Canva 或其他演示工具并制作演示文稿。文献检索取决于平台联网工具以及开放或授权访问。付费墙、全文缺失和索引覆盖会限制核验范围。文件解析依赖可用的读取工具，扫描 PDF 可能需要 OCR，表格、公式和排版可能需要人工核对。运行验收在 Codex CLI 中使用 Markdown 测试材料完成。桌面版、IDE 及其他 Agent Skills 平台的发现、解析和工具支持可能不同。无联网能力时可提供检索方案并使用你提交的资料。跨对话请保留进度快照和相关文件。请遵守课程 AI 使用与披露要求，并亲自审核提交内容。
