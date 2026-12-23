# AcademicFlow AI V2.1

[English](#english) · [简体中文](#简体中文) · [Changelog](CHANGELOG.md)

## English

### Project Introduction

AcademicFlow AI is an installable Agent Skill that helps students turn assignment requirements into a research and writing plan, a reviewed submission candidate, and an optional classroom presentation.

### Human-in-the-loop Workflow

```mermaid
flowchart TD
    A[Assignment Analysis & Planning] --> B[Paragraph Guidance & On-demand Research]
    B --> C{Need an Evidence Check?}
    C -->|Yes| D[Evidence & Citation Check]
    C -->|No| E[Final Assignment Review]
    D --> E
    E --> K{Word delivery?}
    K -->|Yes| L[Revised Word document]
    K -->|No| F{Need Presentation?}
    L --> F
    F -->|Yes| G[PPT Content & Speech]
    F -->|No| J([Completed])
    G --> H{Need Q&A?}
    H -->|Yes| I[Personalized Q&A]
    H -->|No| J
    I --> J

    classDef decision fill:#FFF2D9,stroke:#C5A15C,color:#73551D;
    classDef process fill:#E8EFF8,stroke:#7995B8,color:#243F60;
    classDef terminal fill:#DCECE2,stroke:#54866B,color:#234D36;
    class C,F,H decision;
    class A,B,D,E,G,I process;
    class J terminal;
```

**AI guides. Students decide. Evidence matters.**

AcademicFlow AI keeps students in control of their academic work. The AI provides structured writing guidance, research evidence, and personalized presentation support, while students make their own decisions and complete their own writing.

### Core Features

- Rubric-led analysis, 3–6 topics where applicable, three thesis directions and a user-approved structure.
- One paragraph at a time, with complete sentence guidance, a single bilingual example per sentence and an integrated reference paragraph where course rules allow.
- On-demand research with a five-column source table under every evidence-bearing sentence, assignment-specific citations and optional claim-to-source checks.
- Final-draft review, reference reconciliation from actual citations and optional editable Word delivery for the confirmed manuscript where course policy allows.
- Optional presentation with approved slide content, one bilingual speech register and a single Q&A sheet on opt-in.
- Progress export and recovery plus fixed-topic and technical routing.

### Installation

The package follows the [Agent Skills specification](https://agentskills.io/specification). The documented local target is [Codex desktop, CLI and IDE](https://learn.chatgpt.com/docs/build-skills). See [the release regression report](tests/pre-release-regression.md) for actual coverage. Other hosts require their own installation and runtime checks.

1. Clone [v2.1.0](https://github.com/LannieProject/academic-writing-workflow/releases/tag/v2.1.0) with `git clone --branch v2.1.0 https://github.com/LannieProject/academic-writing-workflow.git` in a staging folder. Previous releases are available on the [releases page](https://github.com/LannieProject/academic-writing-workflow/releases).
2. Copy `SKILL.md`, `references/` and `templates/` together into `~/.agents/skills/academic-writing-workflow/` for personal use or `.agents/skills/academic-writing-workflow/` at the root of the intended Codex project.
3. Check the picker for `academic-writing-workflow` or type `$academic-writing-workflow` in a new chat. If absent, check for an extra nesting layer and restart Codex. The expected path ends in `skills/academic-writing-workflow/SKILL.md`.
4. To update a personal installation, back up your edits and replace the old installed folder with a fresh copy of the complete package. Copying the new files over the old folder can leave obsolete modules installed. To uninstall, remove that copy or disable the skill in Codex. Keep assignment files and snapshots outside the installed folder.

**One-prompt installation**

> Download AcademicFlow AI from the v2.1.0 GitHub tag in LannieProject/academic-writing-workflow and install it into my chosen Codex project. Check this host’s official Agent Skills installation instructions. In Codex, install SKILL.md, references/ and templates/ together under ~/.agents/skills/academic-writing-workflow/ or the target project’s .agents/skills/academic-writing-workflow/. Preserve the folder name and relative paths. Ask before replacing an existing installation or editing configuration. Verify skill discovery in a new session and show how to invoke it. If installation is blocked, report the blocker and give the host’s manual steps.

### Usage Examples

> Use $academic-writing-workflow to analyze my brief and Rubric. Discuss in Chinese and use English for submission.

After approving the structure, say “Start with the first Introduction paragraph.” Use “Next paragraph” to continue. Upload the final draft for Rubric review and reference reconciliation or ask “Does this paper support my sentence?” for a focused check.

See [workflow examples](examples/workflows.md) and [acceptance scenarios](tests/acceptance.md).

### Workflow Details

Confirm the assignment → choose a topic and thesis when applicable → approve the structure → plan and research one paragraph at a time → use course-permitted example material to write independently → upload the final draft → review, reconcile citations and choose findings only or revised Word delivery → choose whether to prepare a presentation. After slide approval pick Simple English or Academic English. After script approval decide whether to receive one cheat sheet with 5–10 questions.

### Limitations

Literature search depends on host web tools and public or licensed source access. Paywalls, missing full text and incomplete indexes can limit what can be verified. File parsing depends on the available readers. Scanned PDFs may need OCR, and tables, equations or layout can require manual review. Runtime acceptance was exercised in Codex CLI using Markdown fixtures. Desktop, IDE and other Agent Skills hosts may differ in discovery, parsing, or tool support. Offline research returns search plans and works from supplied evidence. Presentation deliverables are copy-ready text. You assemble the deck in PowerPoint, Canva or another presentation tool. Retain sources and progress exports yourself for cross-chat recovery. Use only assistance allowed by the course and review all material before submitting.

## 简体中文

### 项目介绍

AcademicFlow AI 是可安装的学术写作与课堂演讲 Agent Skill。它以作业要求和 Rubric 为依据，并由你确认关键学术决定。

### 用户参与式工作流

```mermaid
flowchart TD
    A[作业分析与规划] --> B[逐段写作指导与按需检索]
    B --> C{需要证据核验吗？}
    C -->|需要| D[证据与引用核验]
    C -->|不需要| E[最终作业审核]
    D --> E
    E --> K{需要 Word 交付吗？}
    K -->|需要| L[修订版 Word 文档]
    K -->|不需要| F{需要演讲准备吗？}
    L --> F
    F -->|需要| G[PPT 内容与演讲稿]
    F -->|不需要| J([已完成])
    G --> H{需要问答准备吗？}
    H -->|需要| I[个性化问答准备]
    H -->|不需要| J
    I --> J

    classDef decision fill:#FFF2D9,stroke:#C5A15C,color:#73551D;
    classDef process fill:#E8EFF8,stroke:#7995B8,color:#243F60;
    classDef terminal fill:#DCECE2,stroke:#54866B,color:#234D36;
    class C,F,H decision;
    class A,B,D,E,G,I process;
    class J terminal;
```

**AI 提供指导，学生自主决策，学术证据贯穿始终。**

AcademicFlow AI 提供结构化写作指导、学术研究证据及个性化演讲辅助，同时保留学生自主选择、独立思考和完成写作的权利。

### 功能

- 根据作业与 Rubric 规划。开放题目时提供 3–6 个选题，需要 Thesis 时提供三个方向，写作结构由用户确认。
- 每次指导一个段落，逐句提供一个英文例句和完整译文。课程允许时附综合参考段落。
- 写作时按需检索，每个需要证据的句子下方展示五列候选文献表，沿用指定引用格式。
- 从最终稿提取实际引用并对照 Rubric 审核。用户可以只获取审核意见，或在课程允许时选择修订稿 Word 交付。
- 演讲可选。用户确认幻灯片内容并选择一种讲稿语体。问答仅在用户同意后以一份 Cheat Sheet 提供。
- 支持进度导出与恢复、固定题目和技术作业。

### 安装

本技能采用 [Agent Skills 规范](https://agentskills.io/specification)。本地安装路径依据 [Codex 官方文档](https://learn.chatgpt.com/docs/build-skills)。实际验证范围见 [正式发布回归报告](tests/pre-release-regression.md)。

1. 在临时目录运行 `git clone --branch v2.1.0 https://github.com/LannieProject/academic-writing-workflow.git`，获取 [v2.1.0 正式版](https://github.com/LannieProject/academic-writing-workflow/releases/tag/v2.1.0)。历史版本可从[发布页面](https://github.com/LannieProject/academic-writing-workflow/releases)获取。
2. 将 `SKILL.md`、`references/` 和 `templates/` 一起复制到 `~/.agents/skills/academic-writing-workflow/` 供个人使用，或复制到目标项目根目录的 `.agents/skills/academic-writing-workflow/`。
3. 在新会话输入 `$academic-writing-workflow` 或从技能选择器选择。如果未显示，请确认目录没有重复嵌套，再重启 Codex。
4. 更新用户级安装时先备份自己修改过的文件，再用完整新版替换原安装目录。逐文件覆盖可能留下已移除的模块。卸载时移除该副本或禁用技能。作业文件及进度快照请单独保存。

**一键安装提示词**

> 请从 GitHub 仓库 LannieProject/academic-writing-workflow 的 v2.1.0 标签下载 AcademicFlow AI，并安装到我指定的 Codex 项目。先核对当前平台的 Agent Skills 官方安装规则。若是 Codex，将 SKILL.md、references/ 和 templates/ 一起安装到 ~/.agents/skills/academic-writing-workflow/ 或目标项目的 .agents/skills/academic-writing-workflow/，保留目录名和相对路径。覆盖现有安装或修改配置前先征求同意。在新会话验证是否识别并说明启动方式。如受限，请报告具体障碍并给出平台官方手动安装步骤。

### 使用示例

> 请用 $academic-writing-workflow 分析作业要求和 Rubric。中文交流，英文提交。

确认写作结构后，可以说「从引言第一段开始」或「下一段」。上传最终稿即可请求 Rubric 审核和引用核对，也可以随时问「这篇文献能支持我这句话吗？」

参阅[流程示例](examples/workflows.md)与[验收场景](tests/acceptance.md)。

### 工作流程详情

确认要求 → 按需选择题目和论点 → 确认结构 → 逐段指导与按需检索 → 用户自主写作 → 上传最终稿并审核引用 → 选择仅获取审核意见或交付 Word 修订稿 → 决定是否准备演讲。确认幻灯片后选一种演讲语体；确认讲稿后再决定是否准备一份含 5–10 个问题的问答速查表。

### 限制

演讲交付物为可复制的文字，由你复制到 PowerPoint、Canva 或其他演示工具并制作演示文稿。文献检索取决于平台联网工具以及开放或授权访问。付费墙、全文缺失和索引覆盖会限制核验范围。文件解析依赖可用的读取工具，扫描 PDF 可能需要 OCR，表格、公式和排版可能需要人工核对。运行验收在 Codex CLI 中使用 Markdown 测试材料完成。桌面版、IDE 及其他 Agent Skills 平台的发现、解析和工具支持可能不同。无联网能力时可提供检索方案并使用你提交的资料。跨对话请保留进度快照和相关文件。请遵守课程 AI 使用与披露要求，并亲自审核提交内容。
