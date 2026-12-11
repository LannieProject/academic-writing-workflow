# Presentation content validation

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
