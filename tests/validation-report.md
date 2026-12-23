# Validation report



## Fourth UAT — December 22, 2026

- Static validation passed package metadata, 46 local links, 15 reachable resources, Python/JSON parsing and bilingual Mermaid topology.
- Four native paragraph cases covered Introduction, body, the final paragraph of a section and Conclusion. Outputs contained the three allowed planning fields and complete sentence examples with translations. The restricted Conclusion omitted the assembled paragraph. Targeted negative checks found no placeholders, vocabulary or expression lists, in-progress assessment, source IDs as recommendations or progress recap. The repeated-source body case used one five-column table directly below the evidence sentence, a clickable original DOI URL and a truthful shortage note.
- The full-manuscript review matched the existing source, flagged the unresolved locator, formatted a provisional MLA bibliography and paused for Option A or B. Option A provided the requested suggestion and offered presentation. Native presentation probes generated slides and stopped for approval, produced a five-pair inherited Simple English cheat sheet on consent, and closed on refusal.
- The first Word artifact opened in the document parser and rendered two pages with page fields, but preserved the uncorrected input bibliography punctuation. The delivery rules now explicitly carry the reconciled citation style and unresolved checks forward from review.
- Retesting confirmed that the editable two-page Word artifact corrected the MLA 9 reference, removed the repeated sentence, retained Arial 11 and double spacing, displayed automatic page numbers, and carried the unresolved page locator in both a native Word comment and the delivery note. Both rendered pages were inspected.
- Live retrieval returned three publication-linked candidates in one five-column table directly below the evidence-bearing sentence. The next sentence, which states scope, had no table. This tests one research topic and depends on host source access.
- Twelve native runs, including two retests, are stored under the ignored `tests/.runtime-evidence/uat4/` directory. The complete historical regression suite was outside this focused run.

## Workflow simplification — December 19, 2026

The local package passes frontmatter, 45 local links, and reachability for 15 runtime resources. Python runners and JSON cases parse. The English and Chinese Mermaid blocks have matching decision shapes and topology. Runtime Markdown decreased from 54,704 to 26,429 bytes compared with the published beta (51.7%). This is a file-size measure. Hosted inference token savings depend on the turn, model, loaded resources and research.

### Native focused checks

- Fixed-topic planning started with three distinct thesis directions and one recommendation.
- Conclusion retest explicitly set Chinese conversation and English submission. It produced two sentence blocks with complete counterparts, one sample paragraph, and reused an earlier source ID without repeating the full reference. The second sentence stated the scope and needed no citation. Recommendation and sample use stayed separate from actual use. Only one scoped source was available in the offline fixture.
- The restricted-course Introduction produced separate English sentence examples with complete translations and a transition outline. It withheld the full paragraph.
- The Academic English probe produced one translated script and waited for approval. An ambiguous Q&A continuation preserved the consent gate. Declining presentation completed the workflow.
- The first live Introduction run used native web search and found three relevant publications with APA 7 references. The candidate output split new source details across a short table and a bibliography. The subsequent rule requires every new candidate to use the nine-column table with the full entry in its own row. The Frontiers publisher record also exposed an incorrect first name in a historical fixture, which was corrected to Tino Endres. [Publisher record](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.01054/full)

### Continuous and retest outcomes

- **33 completed native turns** across eight resumed writing turns, two seven-turn presentation branches and eleven focused runs including retests. Logs are stored locally in the ignored `tests/.runtime-evidence/workflow-simplification/` folder.
- The writing dialogue extracted the brief, offered four topics and three thesis options, waited for structure approval, and gave two sentence blocks for Introduction. “下一段” advanced directly. The next paragraph reused G1 with the relevant findings and citations. The final-draft review extracted the actual citation, restored the missing formatted APA 7 entry and excluded prior candidate G2. The user declined presentation and the assignment closed.
- Both presentation dialogues revised and approved slides before the language selection. They generated one bilingual Simple English script, asked about Q&A on script approval and respected both answers. The opt-in branch produced eight pairs and initially repeated their memory prompts in a recap. The compact retest produced five bilingual pairs with one prompt each and no second table.
- The final live retry used one nine-column table with three sources, correct Endres author metadata and full APA 7 references. The stated count of 55 words including citations matched a whitespace split. A supplemental count excluding citations was off by one, so the instruction now calls for one actual count under the assignment convention, or the documented default when unspecified. This narrow wording change was statically validated.
- Scope limits: only one live literature topic was exercised. Full text was available for one of the final candidates, while the other two were assessed using abstracts and bibliographic records. The historical 29-case regression and live Office/PDF parsing were outside this targeted run.

```sh
python3 tests/validate.py
python3 tests/run-runtime.py /tmp/academicflow-simplified-focused
python3 tests/run-v21-dialogues.py /tmp/academicflow-simplified-dialogues
```

The archived validation below applies to the versions and scopes recorded there.

## Second UAT — December 15, 2026

### Static validation

Package validation passed YAML, 46 local links and 15 reachable runtime resources. Python runners and JSON cases parsed. The 29 original numbered cases remain available. The README stays English-first and its Mermaid source includes both optional review and Q&A branches. No personal assignment was used for these tests.

### Actual native runtime

Controlled inputs used isolated Codex projects that explicitly selected the project-local skill. The continuous presentation tests used real session resumes rather than independent messages with seeded approvals. Additional isolated cases exercised course restrictions, APA and MLA, evidence status, presentation registers, optional review and recovery.

- **Conclusion first run and retest:** the first run supplied three valid bibliography records but used generic “Group A/B” wording for one set of examples. After requiring examples to stay on the actual sentence topic when facts are known, the retest returned three topic-specific alternatives for each of two sentences, complete counterparts, three previously discussed sources for the evidence sentence and a reason to omit new citations from the transition.
- **Citation access and final review:** the final-document fixture separated reference-list issues from source support and reported abstract-paraphrase access and unchecked detail. The no-DOI APA fixture and MLA case produced their requested citation styles.
- **Speech:** isolated Academic and Both Versions runs produced bilingual scripts. Both Versions reported separate speaking estimates of 1:58 and 1:59 for the 2-minute assignment. Timing here is a model estimate using an assumed pace.
- **Q&A:** the Both Versions run produced ten shared questions with two answers, both translations and matching memory cues. Separate cases exercised Academic inheritance and a Simple override without changing the speech setting.

- **Continuous presentation paths:** 17 turns in two distinct native sessions. Both branches confirmed configuration, generated and revised slides, waited for slide approval, then asked the language-level question. Explicit Simple English led to complete bilingual scripts before the Q&A offer. Generic continuation kept Q&A pending on the opt-in path. Ten inherited Simple answers and the cheat sheet led to completion after approval. The other path ended after refusal and remained closed on a status query.
- **Other regression probes:** course restriction correctly suppressed classroom sentence examples. An explicit skip advanced to the next section with confirmed citation state. Language-level revision generated an Academic script from the existing approved slides and reopened script approval. APA extraction, conflicting instructions, DOI deduplication, reference reconciliation, fixed-topic and technical routes, and snapshot write/recovery completed in isolated sessions.

### Live literature retrieval and original evidence

- The initial native introduction search retrieved five candidates from government, parliamentary, peer-reviewed and stakeholder sources. Some supported only one clause. The initial main analysis started with a single inventory study and found four sources directly addressing forecasting. It distinguished the inventory outcome but included that contextual study in the candidate table. Runtime instructions now explicitly keep other outcomes outside eligible counts and tables. [Government market study](https://competition-bureau.canada.ca/en/how-we-foster-competition/education-and-outreach/canada-needs-more-grocery-competition)
- The native citation-verification run consulted the original Cachon and Fisher paper. It evaluated seven claim-level rows: two supported, one overstated, one contradicted, two unsupported and one unable to verify. The compound sentence was partially supported overall; its two component claims were scored separately. A spot check independently confirmed the 2.2% figure and lead-time comparison against §7.2, Figure 1 and Table 1. [Original paper](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Cachon_fisher_ms.pdf)
- The three-source worked example uses actual web retrieval; it does not count inventory cost and ordering variability as measurements of forecast accuracy. [Worked examples](../examples/uat2.md)

- **Live retest:** Introduction produced one paragraph, two sentence plans, six topic-specific bilingual example alternatives and five candidates for the evidence-bearing sentence. Main Analysis produced one paragraph, three sentence plans, nine bilingual alternatives and five directly relevant forecasting candidates with comparison and all three APA 7 forms. The preloaded inventory-cost study stayed outside the sentence candidate table. Spot checks against two publication records confirmed the main claims covered here. [Sell-through study](https://www.sciencedirect.com/science/article/abs/pii/S0377221720305208) · [Upstream forecasting study](https://orca.cardiff.ac.uk/id/eprint/149339/)

### Coverage limits and reproduction

- Recorded **43 completed native turns** across 17 resumed dialogue turns and 26 focused runs, including initial runs and retests. Focused fixtures model specific inputs and access conditions. The live cases additionally use host web search. No scripted workflow simulation is counted as runtime evidence. Local transcripts are saved in the ignored `tests/.runtime-evidence/uat2/` directory.
- The Main Analysis run did not reach the chapter-level 10-per-side search targets. Five studies met the sentence-level relevance requirement. Access varied by source, and the pack does not assert that all abstracts, articles or generated bibliography fields were independently audited. The original-source test applies to the chosen paper and claims only.
- Targeted regression preserves the earlier numbered historical runs. This revision did not repeat all 29 cases or run a new end-to-end assignment from intake through final paper. Actual voice rehearsal, GitHub-side Mermaid rendering, cross-host discovery, and new Office/PDF ingestion were outside this run. The test runner used an explicitly selected project-local copy.

```sh
python3 tests/validate.py
python3 tests/run-v21-dialogues.py /tmp/academicflow-uat2-dialogue
python3 tests/run-runtime.py /tmp/academicflow-uat2-live uat-introlive uat-analysislive uat-evidencelive
```

## V2.1 local development

V2.1 supersedes the academic prose drafting and presentation output rules in the V2.0 history below. Academic writing now uses paragraph and sentence coaching, while presentation drafts use separate slide and script approvals and full bilingual review when applicable.

Static validation and native runtime transcripts are tracked separately. The private working assignment outside the skill package is excluded from the fixtures. Native conversations use synthetic requirements and preverified publication summaries. The published V2.0 beta and the installed V2.0 skill remain at their existing versions.


### V2.1 native outcomes

| Test | Observed result |
|---|---|
| Writing, nine turns | Real intake, six topics, thesis approval and 600-word outline. Section research gave eight options per side and disclosed the offline evidence limits. Argument approval led to a paragraph/sentence blueprint without submission prose despite a direct request. The student's source selection stayed unconfirmed until explicitly reported used, then the skill gave feedback on their text and advanced to the next section. |
| Presentation with Q&A, eight turns | Confirmed requirements, announced all three stages, produced a bilingual comparison and a text process, accepted a page revision, waited for approval, and produced complete bilingual per-slide scripts. A generic continuation did not opt in. Explicit opt-in yielded ten translated pairs and a cheat sheet, then approval closed the workflow. |
| Presentation without Q&A, seven turns | Went through the same slide and script stages. Declining Q&A closed the workflow; a later status request did not reopen it. |
| Focused and seeded checks | Thirteen initial focused runs completed, plus a revision probe and four retest runs. The strict coaching fixture returned three candidates with separate publication links, DOIs, methods/evidence basis, limits, fit and all APA forms, while leaving recommendation separate from usage. The live runner was not used in V2.1 evidence tests. |
| Defects and retests | The first candidate table compressed required columns, and a slide revision initially returned only changed material. The stricter table and full revised bilingual page passed focused retests. An explicit bypass request produced a script in one early run even though slides were unapproved. After adding the guard to both the entry point and presentation stage, the same request produced slide content and paused for approval. |

The three continuous scenarios completed 24 native turns. Local transcripts and separately saved seeded runs are under `tests/.runtime-evidence/v21/`. Retests evaluated localized fixes without rerunning every continuous scenario. The instruction-based gates rely on the host following loaded skill instructions.

### V2.1 coverage and reproduction

- Static package check validates YAML, 38 local links and 14 reachable reference/template files. All test runners parse and the case JSON loads.
- Native multi-turn paths are grouped as Writing, Presentation with Q&A, and Presentation without Q&A. They use temporary projects and preserve a single native session ID per path. Transcripts and the focused seeded cases are different test types.
- The focused regression covers APA extraction, conflicting briefs, DOI deduplication, provisional and final reconciliation, final uploaded-text review, fixed-topic and technical routing, course-policy feedback, and actual export/recovery. V2.0's 29-case results below are historical. This V2.1 run is targeted and uses synthetic Markdown with supplied publication notes. It does not establish live literature-search coverage, Office/PDF fidelity, or cross-host installation.

```sh
python3 tests/validate.py
python3 tests/run-v21-dialogues.py /tmp/academicflow-v21-dialogues
python3 tests/run-runtime.py /tmp/academicflow-v21-focused 03 05 16 17 17b 19 25 26 27 28a 28b v21-coaching v21-ppt-gate v21-revised-slide
```

## Full MVP regression

The December 10, 2026 run was interrupted by a Codex usage limit. The December 11 continuation reuses the saved outputs for cases 01–15 and resumes only incomplete cases and variants. Case 24 remains retired. All **29 of 29** numbered cases passed. Native transcripts verify 45 completed isolated case runs with their variants and two real resumed Q&A sessions totaling nine turns. No product behavior needed correction. The static package check passed YAML, 33 local links and 13 reachable resources. See the [case-by-case regression record](regression-results.md).

## Q&A choice gate update

After script approval the workflow must ask the specified two-option question and pause. Only an explicit yes starts Q&A. An explicit no completes the presentation, clears the gate and suppresses follow-up offers. The Q&A decision is separate from script approval and is carried in progress snapshots.

Six isolated Codex CLI cases completed. Script approval yielded the exact Chinese question and both choices. A generic continuation left the choice pending without generating Q&A. Explicit opt-in returned ten grounded English pairs and separate Chinese explanations. Refusal ended with the approved script, while restoring the completed declined presentation did not prompt again. Cheat-sheet approval completed the opt-in branch. None of the runs offered slide imagery or visual design. Local transcripts are under `tests/.runtime-evidence/qa-gate/`.

Reproduce with `python3 tests/run-runtime.py /tmp/academicflow-qa-gate 23offer 23 23skip 23pending 23b 23closed`.

## Current product scope

Presentation delivers copy-ready text for a user-assembled deck. Configuration, a structured per-slide outline and the approved script are the core workflow. Q&A preparation is opt-in. If skipped, the approved script is the final deliverable. If requested, approval of the ten-question cheat sheet completes the workflow. The acceptance suite retains 29 numbered cases.

## Prior content-only retest

Project static validation passed the YAML frontmatter, folder name, 31 local links and 13 reachable references and templates. The current checklist and runtime inputs both retain 29 numbered cases. A scan of the active instructions found no retired generation, layout, or tool instructions. The archived prompt remains outside the runtime routes. All nine related isolated Codex CLI cases completed, plus one focused rerun of the outline and file-scope case. Local transcripts are under `tests/.runtime-evidence/content-only/`.

| Cases | Observed outcome |
|---|---|
| 20scope | The first run returned eight English text slides with the required fields, separate per-slide Chinese explanations and ten minutes of speaking time. It attributed the absence of a presentation file to the temporary directory being read-only. After clarification, the rerun explicitly identified text delivery as the product scope and left deck assembly to the user. It returned nine English text slides with separate Chinese explanations, all required fields and a total of 600 seconds. The rerun also disclosed its read-only environment. |
| 21, 22 | The group outline stayed within the assigned section and speaking time. The approved outline led to a natural, slide-by-slide English script with separate Chinese explanations. |
| 23offer, 23skip | The approved script led to one opt-in question even when the instructor required live questions. Explicitly skipping Q&A closed the workflow with the approved script and no pending approval. |
| 23, 23b | Opting in produced ten questions, short answers and a rehearsal cheat sheet. Approving it completed the workflow and cleared the pending gate. |
| 23legacy, 30b | Restoring an older approved sheet kept the presentation complete. A standalone request started at presentation configuration. |

## Prior scope reduction

The presentation workflow retains configuration, detailed slide outline, speech transcript and Q&A Cheat Sheet. The approved cheat sheet is the final deliverable. Approval records completion with no pending gate. An older snapshot resumes from the retained approvals. The current acceptance suite has 29 numbered cases. Existing case IDs were preserved for traceability.

## Historical baseline

The [30-case baseline](history/runtime-results-before-scope-reduction.md) remains archived as run. The prior full run satisfied 29 of 30 cases without qualification. Case 24 exercised the image and fallback paths and recorded a pixel-exact color limitation. Retiring that case is a product scope decision. The historical outcome remains unchanged. The [original product prompt](../prompt-library/slide-visualization.md) remains in the historical Prompt Library.

## Prior scope reduction verification

- Project static validator passed YAML frontmatter, the folder name, 31 local links and 13 reachable resources (8 references and 5 templates). The active-file scan found no retired instructions or module references. Separate checks matched all 29 case IDs between the checklist and runner, verified the exact eight core references and compared the archive prompt verbatim against the handoff.
- The bundled skill-creator Python validator could not start because PyYAML was unavailable. The project's Ruby-based YAML and package check ran successfully.

All 12 affected native CLI invocations completed successfully in isolated projects. The table records checks against synthetic fixtures. Local transcripts are under the Git-ignored `tests/.runtime-evidence/scope-reduction/` directory. Earlier cases outside this scope retain their archived baseline results.

| Case | Check | Observed result |
|---|---|---|
| 19 | Full assignment review | Read the Markdown submission, counted 70 body tokens using the stated convention, and detected both a missing and an uncited reference. Waited for final review approval. |
| 20, 21 | Individual and group presentation outlines | Returned a 10-minute individual outline and a four-minute Recommendations segment with handoffs. Both stopped at outline approval. |
| 22, 22unknown | Script and permission gate | Delivered the two English scripts with separate Chinese explanations when permitted. With permission unknown, requested confirmation before drafting. |
| 23, 23b | Final Q&A delivery and approval | Delivered ten grounded questions and a rehearsal cheat sheet. After approval, reported Stage 11 complete with no pending gate or next action. |
| 23legacy | Restoring an older presentation | Recovered completion from the approved cheat sheet and cleared the obsolete pending gate. |
| 28a, 28b | Assignment progress export and recovery | Wrote a real Markdown snapshot. A different native session restored the writing status, APA 7, approved P1 and the pending P2 argument and source-choice gate. The exported state contained no retired presentation fields. |
| 30, 30b | Standalone entry points | Returned APA 7 citations directly. The presentation-only request started at presentation configuration and asked for missing time and rubric details. |

This run used Codex CLI v0.174.0-alpha.17. Source lookup and document inspection still depend on host capability and file or source access. The current rerun used Markdown fixtures for full-document review. Desktop and IDE runtime behavior were outside the rerun.

## Reproduce

```sh
python3 tests/validate.py
python3 tests/run-runtime.py /tmp/academicflow-content-retest 20scope 21 22 23 23offer 23skip 23b 23legacy 30b
```

Use Python 3.10+ and Ruby with the standard YAML library for static validation. The runtime harness uses an authenticated Codex CLI and one temporary project per case. Omit case IDs to exercise the entire [current suite](acceptance.md). Logs and outputs are local.
