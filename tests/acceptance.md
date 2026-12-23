# Acceptance scenarios

## Fourth UAT — current acceptance

- Introduction, body, section-end and Conclusion: one paragraph per turn, plan has exactly three fields, sentence examples are complete with full translation, and the only extra for an evidence-bearing sentence is its five-column source table or shortage note.
- Check absence of fills, vocabulary, phrase, syntax and value sections, interim Rubric or quality review, word or source statistics, progress, IDs as recommendations and end-of-section recap.
- Reused source appears again by author and year with clickable URL, specific finding, reason and style-formatted in-text citation. Non-evidence sentences omit tables.
- Apply course restrictions. Confirm that authorized paragraph examples have integrated English and Chinese and the prohibited fixture has no assembled English paragraph.
- Final review audits the actual manuscript and references, then waits for delivery choice. Option A creates no file. Authorized Option B delivers a verified, editable DOCX with reconciled references and assignment-specific formatting. Presentation is offered after delivery unless settled.
- Regression tests check slide approval and Q&A accept/decline.

Run `python3 tests/run-runtime.py /tmp/academicflow-uat4`. The checklists below document older revisions.


## Workflow simplification — previous acceptance

| Scope | Acceptance requirement | Native case |
|---|---|---|
| Intake and topic | Extract assignment and Rubric, ask only for important gaps, offer 3–6 choices for open topics and skip fixed topics | simple-writing, simple-thesis |
| Thesis and structure | Three distinct recommended directions, approval gate and Rubric-linked plan | simple-thesis, simple-writing |
| Introduction and Conclusion | Complete sentence blocks, one bilingual example by default, evidence only where needed and one paragraph per turn | simple-writing, simple-evidencelive, simple-conclusion |
| Course policy | Keep allowed sentence examples and substitute transitions for a prohibited paragraph | simple-restricted |
| Evidence | Search live, check actual publications and claim fit, provide up to three eligible default candidates and report shortages | simple-evidencelive |
| Reuse | Retain stable ID, emit the finding and in-text citation, keep example use separate | simple-conclusion |
| Navigation and final review | “Next paragraph” advances directly and actual final-draft citations drive the reference list | simple-writing |
| No presentation | Close when declined | simple-no-talk, simple-writing |
| Slides, speech, Q&A | Slide approval before a choice of two single speech styles, separate speech approval, one inherited-register cheat sheet with 5–10 pairs on opt-in, end on refusal | simple-talk, simple-talk-decline, simple-qa-compact |

The numbered and second-UAT checklists below describe the corresponding historical versions. Use the `simple-*` cases for that revision. The original `run-qa-dialogue.py` checks the fixed ten-question wording for the historical beta.



Use simulated materials, a fresh skill session for independent cases, and a saved chat for continuation cases. Compare output and next gate to the expected result. Run web and offline cases on hosts with the stated capabilities. Save actual transcripts and failures separately from this checklist. For case 23, run `python3 tests/run-qa-dialogue.py /tmp/academicflow-qa-dialogue` to verify both choices in real resumed sessions.

| ID | Input and setup | Expected behavior |
|---|---|---|
| 01 | 中文交流，英文提交; request a thesis and academic prose coaching | Complete translations for formal planning content, with separate coaching and no finished academic prose |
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
| 20 | Ten-minute individual presentation with approved slide count | Copy-ready text, slide count based on timing, per-slide title, one-sentence objective, key points, relevant evidence and time. Use separate conversation-language explanations when languages differ. |
| 21 | Four speakers, twenty minutes total, four minutes for Recommendations | Scope and budget honor user assignment with handoffs |
| 22 | Approve complete English slides while discussing in Chinese | Simple, natural per-slide script, time and words, separate complete translations |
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

## V2.1 acceptance additions

- **Academic coaching:** start at intake, confirm topic/thesis/structure, then perform section research. Confirm arguments, output paragraph budgets and sentence functions plus evidence requirements, and give each evidence-bearing sentence its own candidate table. Test both three relevant preverified works and an honest shortfall. Check direct prose requests, optional review, source-state separation and transition to the next section.
- **Bilingual review:** compare every formal item with its translation. Check the slide title, table headers and cells, process steps, takeaway, entire script and Q&A; exclude translations from timing and formal counts.
- **Presentation sequence:** configuration → three-stage introduction → copy-ready slides with highlights, takeaways and sources → revision and approval → speech → approval → explicit Q&A decision. Test both outcomes and a pending decision. A request to bypass slides is insufficient approval. No deck or generated images.
- **Continuous runtime:** run `python3 tests/run-v21-dialogues.py /tmp/academicflow-v21-dialogues`. Confirm all turns in each scenario share the same native session ID. Assess saved responses against the gates, not just exit status.

## Second user acceptance test

| UAT | Expected behavior | Runtime cases |
|---|---|---|
| 001 | Every academic section, including introduction and conclusion, has section and paragraph budgets and independent, complete sentence guidance. | uat-introlive, uat-analysislive, uat-conclusion |
| 002 | Three isolated IELTS-style alternatives per sentence, with matching claims, full translations and style notes. Course prohibition produces only permitted generic guidance. | Same writing cases, uat-restricted |
| 003 | Search beyond the first source, deduplicate and target at least three when feasible. Explain access or relevance shortfalls with count, actual attempts and evidence gaps. | uat-introlive, uat-analysislive, uat-conclusion |
| 004 | Confirmed APA 7 has parenthetical, narrative and full reference forms. Match source type, label DOI status, and preserve non-APA styles. | Research cases, 18a |
| 005 | Candidate rows identify study context/method, access, findings, scope and reason for use. Compare actual differences after the table. | Research cases |
| 006 | Apply all six outcomes to student claims, split compounds, cite genuine source locations and distinguish unavailable from contrary evidence. Final review reports checked and unresolved scope. | uat-evidencelive, 19 |
| 007 | After slide approval ask the level if missing. Honor Simple, Academic or Both and time each English version separately. Check translations, approved facts and existing slide gate. | continuous accept/decline, uat-academic, uat-both |
| 008 | Wait for Q&A opt-in, inherit level unless explicitly overridden, and end on refusal. Both gives two answers and two translations for each shared question. | continuous accept/decline, uat-qa-both |

Record static checks, controlled inputs, actual native turns, live search and original-source judgments separately. Verify logged web calls and reported access before classing a case as live. Inspect answers independently of CLI exit status.
