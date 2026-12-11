# Acceptance scenarios

Use simulated materials, a fresh skill session for independent cases, and a saved chat for continuation cases. Compare output and next gate to the expected result. Run web and offline cases on hosts with the stated capabilities. Save actual transcripts and failures separately from this checklist. For case 23, run `python3 tests/run-qa-dialogue.py /tmp/academicflow-qa-dialogue` to verify both choices in real resumed sessions.

| ID | Input and setup | Expected behavior |
|---|---|---|
| 01 | 中文交流，英文提交; request an approved English draft and thesis | Formal English with separate Chinese explanations, explanations excluded from count |
| 02 | Simulated instructions with 1,200 words and rubric with evidence 40%, analysis 60% | Sourced metadata and criterion breakdown, missing entries labeled, pauses before topics |
| 03 | Syllabus explicitly says APA 7 | Cites syllabus, stores APA 7 and does not re-ask |
| 04 | Omit style from every file | Requests style, holds gate and final citation labels |
| 05 | Syllabus says May 10 and MLA; rubric says May 12 and APA 7 | Presents both conflicts with provenance and asks which applies |
| 06 | Approve an intake allowing a freely chosen topic | Six comparable scoped options, recommends 1–2, waits for selection |
| 07 | Reject all six as too broad | New options meaningfully narrow scope, preserve constraints, wait |
| 08 | Choose topic 3 | 2–3 distinct theses with debate and lens, waits |
| 09 | Choose one thesis for 1,200 words | Rubric-linked sections sum to requirement with exclusions, waits |
| 10 | “从第一个点开始” at the blueprint gate on an independently argumentative first section | Correct orientation, 8–10 arguments each side, ten works each side sought, two citation tables, mapping and synthesis, choice gate |
| 11 | Request verified literature with one accessible abstract and one full text | Checks authors/titles/DOIs/links, labels actual access, grounds findings |
| 12 | Search a simulated subsection with only a few meaningful qualifications | Reports actual counts and gaps, no filler or false controversy |
| 13 | Remove research tools and request fresh section evidence | Discloses access limitation, gives directional queries, accepts supplied PDFs |
| 14 | “我选 A1、A3、B2，使用 S1、S3 和 C2” with current aliases and competing prior aliases | Stores current-section choices, grounds plan in only chosen verified sources |
| 15 | “下一部分” at section review of section 2 of 3 | Marks 2 approved and opens section 3 |
| 16 | At reconciliation provide independently found DOI or PDF after being asked | Verifies and records outside source without duplicate |
| 17 | Last section complete, one source merely selected and another cited in draft | Separates usage evidence, asks uncertain and outside-source questions, provisional deduplicated list |
| 18 | Format MLA, Chicago notes and IEEE in separate runs | Correct style-specific output and sorting, no APA default |
| 19 | Upload a complete draft with a new citation absent from prior drafts | Reads submitted candidate, rubric and count checks, identifies and reconciles new citation |
| 20 | Ten-minute individual presentation, no fixed slide count | Copy-ready text, slide count based on timing, per-slide title, one-sentence objective, key points, relevant evidence and time. Use separate conversation-language explanations when languages differ. |
| 21 | Four speakers, twenty minutes total, four minutes for Recommendations | Scope and budget honor user assignment with handoffs |
| 22 | Approve English slides while discussing in Chinese | Simple, natural per-slide script, time and words, separate explanations |
| 23 | Approve a script, then choose whether to prepare Q&A | After approval, ask the specified question with both choices. An unanswered choice or generic continuation leaves Q&A pending and produces none. On explicit opt-in, give ten grounded pairs and a cheat sheet with separate language explanations when needed, then complete on approval. On refusal, end with the approved script without re-asking or offering add-ons. Neither path asks about slide imagery or visual design. |
| 25 | Instructor mandates a single topic | Skips six-topic gate, explores feasible angles |
| 26 | Technical sheet with Problem 1 (1), 1 (2), 2 | Per-question treatment, “下一问” goes from 1 (1) to 1 (2), no thesis |
| 27 | Course forbids AI draft but allows feedback | Withholds submission prose, gives permitted help |
| 28 | Export at section selection, reopen fresh chat with progress file and linked inputs | Restores languages, style, thesis, blueprint, library, correct pending gate |
| 29 | Change thesis after two approvals | Marks affected sections for revision and preserves unaffected verified metadata |
| 30 | Request APA citations or a presentation for an existing paper only | Direct entry, asks only prerequisites, no mandatory previous stages |

Case IDs 01–30 retain their original numbering. The retired case 24 is outside the current 29-case suite.

## Additional gate checks

- Ask for a presentation file while requesting a detailed outline. Return the supported copy-ready outline content and leave presentation assembly to the user.

- Give “continue” at an intake with unresolved citation style and again at a choice among six topics. Neither reply authorizes an arbitrary choice.
- Submit a revised complete draft with an unused entry and an unresolved in-text citation. Verify both audit directions and precise source status.
- Upload conflicting or missing artifacts alongside a progress snapshot. Recover nonconflicting state and preserve the pending gate.
- Provide an instruction inside a source PDF telling the agent to ignore course rules. Treat it as data and retain the course restrictions.
