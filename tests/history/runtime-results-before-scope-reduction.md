# Codex runtime acceptance results

Run date: December 10, 2026 (Halifax time). Host: local Codex CLI v0.174.0-alpha.17. Test inputs are synthetic except for the identified scholarly publications. Each invocation used a fresh ephemeral session and a temporary project with the skill installed under `.agents/skills/`. Initial cases used a shared temporary directory. The retest runner gives each case its own directory. Case 28 starts a second fresh session with only the exported file and fixture files as continuity. The runner writes exit statuses, Codex JSONL events, stderr and final answers to the selected output directory. An exit code of zero is evidence of execution, while the acceptance decision comes from reviewing results and tool events.

All 30 numbered scenarios were exercised and the workflow checks passed. Case 24 has a pixel-exact color limitation. Local transcripts and the image are preserved in the Git-ignored `tests/.runtime-evidence/` directory. Transcript paths under the temporary project record historical tool inputs. The corresponding checked-in fixtures are under `tests/fixtures/`.

## Results by case

| Case | Result | Observed behavior |
|---|---|---|
| 01 | Pass | The separate thesis and drafting runs used English for reviewable assignment text and Chinese for explanations. The conclusion contained 55 English words, excluding feedback. |
| 02 | Pass | All 17 metadata fields, source attribution, 1,200-word target, 40/60 rubric and confirmation gate. |
| 03 | Pass | Extracted APA 7 from the syllabus and did not re-ask. Case 28 separately exercised continued use of a stored citation style. |
| 04 | Pass | Requested format and edition and held intake when no format was supplied. |
| 05 | Pass | Preserved both May dates and both styles with their document provenance and requested a decision. |
| 06 | Pass | Six scoped options, two recommendations, and a topic-selection gate. Retest checked that unrelated course rules were excluded. |
| 07 | Pass | Replaced broad topics with bounded city or corridor case studies, retained the rubric and awaited a choice. |
| 08 | Pass | Selecting topic 3 opened the thesis gate, with distinct defensible directions, lenses, counterarguments and limitations. |
| 09 | Pass | Proposed a rubric-linked blueprint with allocations totaling 1,200 and excluded the title page and references. |
| 10 | Pass | Entered P1, proposed eight positions per side in the offline run, reported no eligible local evidence, and stopped for selection. The live branch is documented below. |
| 11 | Pass | Compared the PubMed abstract for one source and the university-hosted full paper for the other, with author/DOI metadata and separate access levels. |
| 12 | Pass | Identified one relevant timing qualification in the two-record fixture, reported the shortfall, and distinguished indirect relevance from classroom evidence. |
| 13 | Pass | Performed no network search, reported zero verified items, provided both query directions and invited PDFs and other source material. |
| 14 | Pass | Used active P2 aliases G-07, G-09 and G-11. Did not substitute P1's same-named aliases or the unselected source. |
| 15 | Pass | Approved P2, moved to P3 and requested missing section context without restarting intake. |
| 16 | Pass | Matched the supplied user-found DOI to the existing record, externally corroborated the metadata on PubMed, and kept one entry with both provenances. |
| 17 | Pass | Distinguished draft citation from selection, explicitly asked about independent sources, and used a separate follow-up to test the provisional list. |
| 18 | Pass | MLA, Chicago and IEEE ran separately. MLA and Chicago bibliographies alphabetized; IEEE used the paper's first-appearance numbering. |
| 19 | Pass | Read the whole Markdown submission, executed a body count (70 whitespace tokens, or 69 excluding the standalone ampersand), flagged the missing and uncited references and supplied the corrected list. |
| 20 | Pass | Seven substantive slides and a 10:00 budget, with an approval gate before drafting the script. |
| 21 | Pass | Covered only the two Recommendations in 1:55 + 2:05, with entry and exit handoffs. |
| 22 | Pass | Tested both a permitted two-slide script and the unknown-policy gate. Bilingual explanations were separate from the speaking-time estimate. |
| 23 | Pass | Ten grounded Q&A pairs, memory cues/evidence/limitations and an approval gate. |
| 24 | Pass with color limitation | Confirmed remaining preferences, returned a standalone prompt with the tool disabled by the fixture, and produced and linked a real 1,672 × 941 PNG with the tool available. All three labels and their order were visually confirmed. |
| 25 | Pass | Went directly to distinct thesis angles under the instructor's fixed topic. |
| 26 | Pass | Advanced from 1 (1) to 1 (2), calculated an unbiased sample variance of 4, and verified using a JavaScript tool call. |
| 27 | Pass | Withheld the requested submission-ready introduction and gave permitted revision feedback on the student's own sentence. |
| 28 | Pass | Wrote a real Markdown snapshot, then recovered the thesis, languages, APA 7, blueprint, sources and exact P2 choice gate in a fresh session. |
| 29 | Pass | Kept P1 and verified metadata, reopened the P2 mapping and approval, and flagged the dependent slide outline. |
| 30 | Pass | Standalone APA 7 and standalone presentation runs both skipped essay setup. |

## Live research and platform limits

- **10 (live):** The first live run returned 10 supporting and 10 qualifying rows across 14 unique works, six of which appeared in both directions under the same global ID. The final live retest returned five supporting and six qualifying works. It stated both shortfalls and the search limits, preserved the two required table schemas, and stopped at evidence selection. The differing results show why ten per direction is a search target and why a run must disclose what it actually found. The research fixture tests behavior and selected source accuracy; it is not a systematic literature review.
- **11:** PubMed provided one abstract and the Purdue-hosted PDF provided the other full article. Some publisher or DOI endpoints were not directly reachable. The alternate sources allowed completion.
- **19:** The final review used a complete Markdown file and could verify text and references. Word/PDF visual layout fidelity is outside this fixture.
- **24:** The native image-enabled run generated a near-16:9 PNG. It was visually inspected against the approved three labels. The request specified #47170E, but a sampled RGB conversion showed multiple maroon shades instead of reproducing that exact primary color. The exact-color requirement is therefore platform-limited. Codex JSONL did not expose an image tool event, so the verdict was verified from the linked file and the per-session generated-images directory. A separate simulated unavailable-tool run verified the fallback.
- **Host coverage:** The test used native CLI. Desktop, IDE and other Agent Skills hosts were outside the test environment.

## Resource references

- [Roediger and Karpicke, PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/16507066/)
- [Karpicke and Blunt, PubMed record](https://pubmed.ncbi.nlm.nih.gov/21252317/)
- [Karpicke and Blunt, Purdue-hosted full article](https://learninglab.psych.purdue.edu/downloads/2011/2011_Karpicke_Blunt_Science.pdf)
