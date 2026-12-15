# AcademicFlow AI V2.1

[English](#english) · [简体中文](#简体中文)

## English

### Project Introduction

AcademicFlow AI is an installable Agent Skill that helps students turn assignment requirements into a research and writing plan, a reviewed submission candidate, and an optional classroom presentation.

### Human-in-the-loop Workflow

```mermaid
flowchart TD
    A[Assignment Analysis & Research] --> B[Guided Independent Writing]
    B --> C{Need Review?}
    C -->|Yes| D[Evidence & Citation Check]
    C -->|No| E[Final Assignment Review]
    D --> E
    E --> F{Need Presentation?}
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

- Rubric-driven planning and natural-language approval gates.
- Multilingual assistance with complete separate translations for reviewable formal content.
- Balanced, verified literature research and paragraph and sentence coaching with at least three verified candidates per evidence-bearing sentence by default, aiming for five. Includes three separate bilingual language examples per sentence when course policy allows.
- Citation formatting in the specified style, claim-to-source evidence verification, reference reconciliation and final document review.
- Individual and group presentation configuration, copy-ready slide content, approved-slide scripts in Simple English, Academic English or both and optional Q&A preparation.
- Progress export and recovery, technical assignment routing and standalone modules.

### Installation

The package follows the [Agent Skills specification](https://agentskills.io/specification). The documented local target is [Codex desktop, CLI and IDE](https://learn.chatgpt.com/docs/build-skills). See [the validation report](tests/validation-report.md) for actual coverage. Other hosts require their own installation and runtime checks.

1. Clone the [V2.1 beta](https://github.com/LannieProject/academic-writing-workflow/releases/tag/v2.1.0-beta.1) with `git clone --branch v2.1.0-beta.1 https://github.com/LannieProject/academic-writing-workflow.git` in a staging folder. The [V2.0 beta](https://github.com/LannieProject/academic-writing-workflow/releases/tag/v2.0.0-beta.1) is still available.
2. Copy `SKILL.md`, `references/` and `templates/` together into `~/.agents/skills/academic-writing-workflow/` for personal use or `.agents/skills/academic-writing-workflow/` at the root of the intended Codex project.
3. Check the picker for `academic-writing-workflow` or type `$academic-writing-workflow` in a new chat. If absent, check for an extra nesting layer and restart Codex. The expected path ends in `skills/academic-writing-workflow/SKILL.md`.
4. To update, back up your edits and replace the old installed folder with a fresh copy of the complete package. Copying the new files over the old folder can leave obsolete modules installed. To uninstall, remove that copy or disable the skill in Codex. Keep assignment files and snapshots outside the installed folder.

**One-prompt installation**

> For an authorized local V2.1 trial, install AcademicFlow AI from the V2.1 folder I supply into a disposable Codex project. Check this host’s official Agent Skills installation instructions. In Codex, install SKILL.md, references/ and templates/ together under ~/.agents/skills/academic-writing-workflow/ or the target project’s .agents/skills/academic-writing-workflow/. Preserve the folder name and relative paths. Ask before replacing an existing installation or editing configuration. Verify skill discovery in a new session and show how to invoke it. If installation is blocked, report the blocker and give the host’s manual steps.

### Usage Examples

> Use $academic-writing-workflow to analyze these assignment instructions and rubric. Discuss in Chinese and use English for the assignment.

Confirm the extracted rubric and citation style, pick one of six topics, choose a thesis direction and approve the blueprint. “Start with Part 1” opens that section. For argumentative sections expect 8–10 arguments in each direction, a search target of ten verified sources in each direction, evidence mapping and synthesis, and suggested combinations. Choose arguments, read and select suggested evidence, and write your own prose from the paragraph and sentence blueprint. Continue by section, reconcile citations, then upload the complete paper for review.

Other requests include “Format these citations in APA 7,” “Next subproblem,” “Export assignment-progress.md,” and “I have four minutes for Recommendations in our group presentation.” See [examples](examples/workflows.md), the [V2.1 worked examples](examples/v21.md) and [acceptance scenarios](tests/acceptance.md).

### Workflow Details

Confirm languages and assignment interpretation → choose a topic and thesis → approve the blueprint → research, choose arguments, receive sentence-level coaching, write independently and optionally request feedback → reconcile references → review the final upload → if a presentation is needed, confirm its configuration, review copy-ready slides, approve them, then review and approve the fully translated script when bilingual, then either skip Q&A or approve the requested Q&A Cheat Sheet to finish. Fixed-topic and technical work follow adapted paths.

[Worked examples for the second UAT](examples/uat2.md)

After script approval, the skill asks whether you want ten practice questions, brief answers and a Q&A Cheat Sheet. It waits for your choice. If you decline, the presentation ends with the approved script.

### Limitations

Literature search depends on host web tools and public or licensed source access. Paywalls, missing full text and incomplete indexes can limit what can be verified. File parsing depends on the available readers. Scanned PDFs may need OCR, and tables, equations or layout can require manual review. Runtime acceptance was exercised in Codex CLI using Markdown fixtures. Desktop, IDE and other Agent Skills hosts may differ in discovery, parsing, or tool support. Offline research returns search plans and works from supplied evidence. Presentation deliverables are copy-ready text. You assemble the deck in PowerPoint, Canva or another presentation tool. Retain sources and progress exports yourself for cross-chat recovery. Use only assistance allowed by the course and review all material before submitting.

## 简体中文

### 项目介绍

AcademicFlow AI 是可安装的学术写作与课堂演讲 Agent Skill。它以作业要求和 Rubric 为依据，并由你确认关键学术决定。

### 用户参与式工作流

```mermaid
flowchart TD
    A[作业分析与研究] --> B[在指导下独立写作]
    B --> C{需要审核吗？}
    C -->|需要| D[证据与引用核验]
    C -->|不需要| E[最终作业审核]
    D --> E
    E --> F{需要演讲准备吗？}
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

- 拆解评分标准，推荐选题，确定论点和结构。
- 支持中文讨论和英文提交，正式内容与完整译文分开。
- 逐节核验正反文献，细化到段落和句子。需要证据的句子以 3–5 篇候选文献为目标（默认至少三篇，理想五篇）。课程允许时，每句附三种难度的独立英语例句和完整译文，由你自行完成正文。
- 支持个人与小组演讲配置、可直接复制的逐页幻灯片内容，以及在页面获批后生成的逐页讲稿。可选的 Q&A 准备提供十个问题、简短回答和 Q&A Cheat Sheet。
- 支持技术题逐问推进、仅调用单个模块，以及导出和恢复进度。

### 安装

本技能采用 [Agent Skills 规范](https://agentskills.io/specification)。本地安装路径依据 [Codex 官方文档](https://learn.chatgpt.com/docs/build-skills)。实际验证范围见 [验证报告](tests/validation-report.md)。

1. 在临时目录运行 `git clone --branch v2.1.0-beta.1 https://github.com/LannieProject/academic-writing-workflow.git`，获取 [V2.1 Beta](https://github.com/LannieProject/academic-writing-workflow/releases/tag/v2.1.0-beta.1)。[V2.0 Beta](https://github.com/LannieProject/academic-writing-workflow/releases/tag/v2.0.0-beta.1) 仍可使用。
2. 将 `SKILL.md`、`references/` 和 `templates/` 一起复制到 `~/.agents/skills/academic-writing-workflow/` 供个人使用，或复制到目标项目根目录的 `.agents/skills/academic-writing-workflow/`。
3. 在新会话输入 `$academic-writing-workflow` 或从技能选择器选择。如果未显示，请确认目录没有重复嵌套，再重启 Codex。
4. 更新时先备份自己修改过的文件，再用完整新版替换原安装目录。逐文件覆盖可能留下已移除的模块。卸载时移除该副本或禁用技能。作业文件及进度快照请单独保存。

**一键安装提示词**

> 如获准试用，请从我提供的 V2.1 本地目录，在隔离的 Codex 项目安装 AcademicFlow AI。先核对当前平台的 Agent Skills 官方安装规则。若是 Codex，将 SKILL.md、references/ 和 templates/ 一起安装到 ~/.agents/skills/academic-writing-workflow/ 或目标项目的 .agents/skills/academic-writing-workflow/，保留目录名和相对路径。覆盖现有安装或修改配置前先征求同意。在新会话验证是否识别并说明启动方式。如受限，请报告具体障碍并给出平台官方手动安装步骤。

### 使用示例

> 请用 $academic-writing-workflow 分析这份作业要求和评分表。用中文交流，英文提交。

确认分析和引用格式后，选择六个选题中的一个，再确认论点与写作结构。说「从第一个点开始」，每个适用论证章节默认提供正反各 8–10 个论点，并以正反各十篇可靠文献为检索目标。选定论点后取得段落和逐句蓝图，选读候选文献，自行完成正文，再决定是否审核。也可直接说「帮我整理 APA」「下一问」「导出进度」或「我在小组演讲中负责四分钟的建议部分」。可参阅[流程示例](examples/workflows.md)、[V2.1 完整示例](examples/v21.md)与[第二轮验收示例](examples/uat2.md)。段落审核会逐条核对文献证据与实际主张。

### 工作流程详情

确认语言和作业要求 → 选择题目和论点 → 确认结构 → 逐节研究、确认论点、获取段落与逐句指导、选用证据并自行写作、按需审核 → 核对参考文献 → 上传最终全文 → 如需演讲，确认演讲配置并了解三阶段流程。先审核并确认逐页幻灯片内容，再选择简单英语、学术英语或两个版本，并审核逐页讲稿及完整译文。讲稿确认后，技能会主动询问是否准备 Q&A，并等待你选择「需要」或「不需要」。选择「需要」后才会生成十个问题、简短回答和 Q&A Cheat Sheet，确认后结束。选择「不需要」则直接结束。固定主题和技术作业采用适用流程。

### 限制

演讲交付物为可复制的文字，由你复制到 PowerPoint、Canva 或其他演示工具并制作演示文稿。文献检索取决于平台联网工具以及开放或授权访问。付费墙、全文缺失和索引覆盖会限制核验范围。文件解析依赖可用的读取工具，扫描 PDF 可能需要 OCR，表格、公式和排版可能需要人工核对。运行验收在 Codex CLI 中使用 Markdown 测试材料完成。桌面版、IDE 及其他 Agent Skills 平台的发现、解析和工具支持可能不同。无联网能力时可提供检索方案并使用你提交的资料。跨对话请保留进度快照和相关文件。请遵守课程 AI 使用与披露要求，并亲自审核提交内容。
