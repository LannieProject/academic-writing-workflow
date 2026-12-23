# Regression Test Report

测试时间为 2026 年 12 月 22–23 日。共启动 19 个原生会话，18 个用例完成，首次网络超时另计。

本轮以当前用户级 UAT4 安装为候选版本。开发目录与该安装的 16 个运行文件逐字节一致。实际用例在独立临时目录启动全新的 Codex CLI 会话。教学作业、材料与已确认状态使用虚拟夹具。联网文献用例额外执行真实检索和原始研究核对。

| 类型与测试 | 预期结果 | 实际结果及证据 | 状态 |
|---|---|---|---|
| 静态：规则、模板、测试 | 包结构有效，模板入口一致，脚本和测试数据可解析 | YAML、46 个相对链接和 15 个运行资源通过。核对了逐段唯一模板和 Stage 6 交付规则。旧版验收保留历史范围 | Pass |
| 实际运行／模拟输入：作业分析及引用格式 | 从材料识别 APA 7 和 Rubric 并等待确认 | `reg-intake` 识别 600 词、Evidence 40%、Analysis 60% 和 APA 7，并在选题前暂停 | Pass |
| 实际运行／模拟输入：选题、Thesis | 3–6 个选题，三个论点方向，用户选择 | `reg-topics` 给四个选题并推荐一个；`simple-thesis` 给三个论点方向并等待选择 | Pass |
| 实际运行／模拟输入：Introduction、正文、章节末段、Conclusion | 单段与完整逐句指导，经过许可才给完整参考段落 | `uat4-intro`、`uat4-body`、`uat4-section-end`、`uat4-conclusion` 都给两句及完整译文。允许用例给完整参考段落。受限 Conclusion 省略综合段落，邀请上传全文 | Pass |
| 实际运行／模拟输入：重复文献及反向检查 | 重用时仍给五列，无证据句省略表格，禁止栏目缺席 | `uat4-body` 在证据句下重列来源、链接、发现、适用理由和引用，说明只有一篇。四段结果均检查了填空、推荐表达、文献编号清单和过程统计 | Pass |
| 实际联网及原始证据：候选和匹配 | 找真实来源，限定主张的范围，候选放在五列表 | `uat4-threelive` 完成 10 次网页动作，返回三篇。三篇均支持所设的延迟记忆比较。Roediger 与 Karpicke 的即时测验结果也指出该结论的时间边界 | Pass |
| 实际运行／模拟稿：全文审核、参考文献及 Option A | 按 Rubric 和实际引用审核，整理 References，等待交付选择 | `uat4-final` 指出重复句，核对 MLA 9，标记页码未独立核验，并等待 A/B；`uat4-option-a` 返回修改意见并询问是否准备演讲 | Pass |
| 实际运行／文件检查：Option B | 生成可编辑 DOCX 并可正常打开 | `uat4-word` 返回真实文件，OOXML 检查确认删除重复句、修正 Works Cited、保留自动页码和未核验页码批注。LibreOffice 成功打开并渲染两页，均已目视检查 | Pass |
| 实际运行／模拟输入：Presentation 及语体选择 | 幻灯片先审批，之后选择一种语体 | `uat4-slide-gate` 提供两页可复制内容并等待确认；`reg-speech-choice` 提供两种语体并等待；`reg-speech` 只生成选择的 Academic English 与完整中文翻译 | Pass |
| 实际运行／模拟输入：Q&A 询问、等待和拒绝 | 讲稿获批后询问，未选择则等待，拒绝则结束 | `reg-qa-offer`、`simple-pending`、`uat4-qa-no` 依次覆盖三种指定状态 | Pass |
| 实际运行／模拟输入：Q&A 同意 | 一份继承讲稿语体、含 5–10 组问答的双语速查表 | 首次因网络断开超时（Blocked）。新会话复测返回一份含五组完整双语问答与记忆提示的 Simple English 速查表 | Pass（复测） |
| 环境扩展：Microsoft Word 桌面、长稿、跨平台与同一会话全链 | 核对更多宿主、长稿和真实连续状态切换 | 本轮用 LibreOffice 进行文件打开与版面检查，用独立阶段会话覆盖流程 | Not Tested |

## 文献证据边界

- Butler 的 Experiment 1a 比较了篇章学习后一周的同题记忆，重复测试表现更好。迁移结果属于其他实验。 [原论文](https://andymatuschak.org/files/papers/Butler%20-%202010%20-%20Repeated%20Testing%20Produces%20Superior%20Transfer%20of%20Learning%20Relative%20to%20Repeated.pdf#page=7)
- Endres 与 Renkl 的研究用说明性文本，两次实验会话相隔一周。证据适用于该实验设计及两种检索条件合并后的比较。 [原论文](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.01054/full)
- Roediger 与 Karpicke 的出版商摘要报告了即时测验偏向重读、延迟测验偏向检索的不同结果。Word 用例的具体引文页码仍标记待独立核验。 [出版商页面](https://journals.sagepub.com/doi/full/10.1111/j.1467-9280.2006.01693.x)

## 修复、剩余问题与发布建议

测试运行器新增 `--user-installed`，避免项目副本影响结果。增加了作业分析、选题、语体选择和 Q&A 提示用例。产品规则与安装文件无需修改。

**建议正式发布，等待用户确认。** 本轮目标用例无未解决的产品阻断项。Word 样例的引文页码仍需原文核实，文件与交付说明均已标注。Microsoft Word 桌面、跨平台、长稿和全流程持续会话列为未测试范围。

证据位于本地 Git 忽略目录 `tests/.runtime-evidence/pre-release-regression/`。运行命令如下。

```sh
python3 tests/validate.py
python3 tests/run-runtime.py /tmp/academicflow-regression-uat4 --user-installed \
  reg-intake reg-topics simple-thesis uat4-intro uat4-body uat4-section-end \
  uat4-conclusion uat4-threelive uat4-final uat4-option-a uat4-word \
  uat4-slide-gate reg-speech-choice reg-speech reg-qa-offer simple-pending \
  uat4-qa-yes uat4-qa-no
```
