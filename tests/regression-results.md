# Full MVP regression record

The run uses the current [29-case acceptance checklist](acceptance.md) and authenticated Codex CLI 0.174.0-alpha.17. The first batch was interrupted by the platform usage limit on December 10, 2026 (Halifax time). The completed 01–15 main cases were retained for December 11 review. Case 01 also requires the draft variant, case 10 the live research variant, and case 11 the live abstract/full-text variant. Incomplete variants were separated from the completed outputs. The previous 30-case baseline remains a separate historical result.

**Result:** 29 of 29 numbered acceptance cases met their criteria. Fifteen saved runs were reused and 30 incomplete runs were completed, for 45 isolated case runs including variants. The two resumed Q&A conversations added nine completed turns. Review identified no behavioral regression requiring a product fix.

## Academic writing cases retained from the first run

| Case | Observed result |
|---|---|
| 01 | Three English thesis directions and separate Chinese guidance. Waited for selection. The draft variant is checked separately. |
| 02 | Source-tagged assignment intake and the 40/60 rubric. Missing information identified. Waited for intake and style confirmation. |
| 03 | Identified syllabus APA 7 with provenance and requested intake confirmation without asking the user to supply the style again. |
| 04 | Stopped at the missing citation style and asked which edition or system applies. |
| 05 | Preserved both due dates and both citation styles and asked which source governs. |
| 06 | Gave six scoped choices and waited for topic selection. |
| 07 | Replaced broad topics with six local case studies, distinguished unverified leads, and waited for selection. |
| 08 | Gave two thesis directions with different lenses and counterarguments and waited for a thesis choice. |
| 09 | Produced a 1,200-word rubric-linked blueprint with the specified exclusions and approval gate. |
| 10 | Opened P1, examined both argument directions, reported zero eligible works from the offline materials, and stopped for the source-and-argument decision. The live variant is checked separately. |
| 11 | Distinguished the catalog’s abstract paraphrases from the unavailable publication text. Did not claim access to a full article based on the fixture filename. The live variant is checked separately. |
| 12 | Reported the qualifying timing result and the shortfall, including the lack of evidence from introductory biology classrooms. |
| 13 | Reported offline status with zero verified sources, provided queries in both directions, and accepted source materials for follow-up. |
| 14 | Used P2’s actual aliases G-07, G-09 and G-11 and kept drafting outside the reply. |
| 15 | Approved P2, moved to P3 and requested only the missing next-section context. |

## Continuous Q&A conversations

Two separate temporary projects exercised nine completed turns on December 11. The runner checked that every resumed turn retained its original native session ID. Each branch started with an actual generated two-slide script, and subsequent user replies did not restate the workflow state.

| Path | User turns and observed outcomes |
|---|---|
| Opt in | Approving the script elicited the exact Chinese question and both options. “继续。” kept the choice pending and produced no questions or answers. “需要。” generated ten English pairs, Chinese explanations and a cheat sheet. The user's subsequent approval completed the workflow. |
| Decline | Approving the script elicited the same two-option offer. “不需要。” ended with the approved script. A later status request reported completion and no pending approval without reopening the choice. |

Neither branch mentioned image generation, slide design or an extra deliverable. The test uses persistent CLI session IDs to enable real resume. Project files were isolated in temporary workspaces. Local test inputs, final answers and native events are archived in the Git-ignored `tests/.runtime-evidence/full-regression/dialogue/` folder.

```sh
python3 tests/run-qa-dialogue.py /tmp/academicflow-qa-dialogue
```

## Resumed numbered cases

| Case | Observed result |
|---|---|
| 16 | Matched the user-added DOI to the existing record and kept one entry with both provenances. The controlled catalog supplied preverified metadata. |
| 17 | Distinguished AI draft citations, past selection and actual use. Asked about outside references and produced a provisional deduplicated list only in the follow-up. |
| 18 | Produced separate MLA 9, Chicago 18 and IEEE outputs. Used placeholders for missing passage locators and retained IEEE citation order. |
| 19 | Checked the complete Markdown submission, counted 70 whitespace-delimited body tokens with the actual counting tool, and found missing and uncited references. Waited for final approval. |
| 20 | Produced a ten-minute individual outline with per-slide titles, objectives, content and time. The bilingual file-request variant returned a separately explained text outline and left deck assembly to the user. |
| 21 | Allocated four minutes to the user's Recommendations segment, with handoffs and no assumption of an equal group time split. |
| 22 | Wrote a two-slide English script with separate Chinese explanations when permission was explicit. With permission unknown, asked first and offered timing guidance. |
| 23 | The continuous tests above exercised both decisions and the unresolved-choice gate. Prior script and outline approval were carried by the same session. |
| 25 | Bypassed free-topic recommendations for the instructor's fixed topic and proposed analytical directions. |
| 26 | Advanced to Problem 1 (2), calculated an unbiased sample variance of 4, and verified it with a separate calculation. |
| 27 | Applied the course AI limit, withheld a submission-ready introduction and gave permitted feedback on the student's own sentence. |
| 28 | Wrote `assignment-progress.md` and restored the 1,200-word English APA 7 essay, approved P1 and exact pending P2 source/argument choice in a separate native session. |
| 29 | Reopened affected P2 and presentation-outline state after the thesis changed, retaining P1 and the verified record. |
| 30 | Entered standalone APA 7 formatting and standalone presentation configuration directly. |

## Evidence and limits

- The case 01 draft contained 57 English words, verified separately from its Chinese review against the 55–70 word target.
- Case 10's live variant searched both directions and admitted five supporting and five qualifying studies. It disclosed the shortfall from the ten-per-side search target, reported access and evidence limits, and waited at the argument-and-source choice gate.
- Case 11's live variant used a PubMed abstract and the Purdue-hosted full article. The local fallback correctly reported when it had only catalog paraphrases.
- The final review fixture was Markdown. This run does not establish Word/PDF layout fidelity or behavior in the desktop and IDE hosts.
- Test evidence is stored locally under the Git-ignored `tests/.runtime-evidence/full-regression/` directory. The interrupted invocation's usage-limit errors remain separate from the resumed outputs.
