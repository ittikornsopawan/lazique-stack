# Verification package: LaziqueStack — 20 skills (Claude Code plugin)

## Deliverable
Plugin at `/Users/ittikorn/Workspaces/lazique-stack` (no git repo, so no commit id; state as of 2026-12-01 ~11:30):
`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `README.md`, `skills/<20 skills>/` (SKILL.md, references, assets, scripts, evals/).
Built from `handoff.md` in a `/loop`, one skill at a time: grilling via AskUserQuestion, then skill-creator (quick-test mode chosen by the user).

## Acceptance criteria
Source: the user's /loop instruction ("20 skills from handoff.md; use grill-me, ask with AskUserQuestion in Thai with English tech terms, one skill at a time; after the info is complete, use skill-creator to create the skill") plus handoff.md §9 (skill list), §3.1/§19.2–19.3/§22A (invocation, standalone and orchestration compatibility). The packaging and testing-depth decisions come from the user's own answers (framework round, Q1–Q5).

- AC-01 Exactly the 20 skills named in handoff §9 exist, with valid SKILL.md frontmatter (name = folder, description ≤ 1024 chars).
- AC-02 Shareable plugin, invocable as `lazique-stack:{skill}` (user answer: "follow the handoff format; shareable like shared skills"). The plugin validator passes.
- AC-03 Every skill was grilled with AskUserQuestion in Thai (tech terms in English), and every question has a recorded answer.
- AC-04 Every skill was created through the skill-creator process at the depth the user chose ("Draft + quick test"): SKILL.md plus ≥2 test cases in skill-creator format, executed with the skill.
- AC-05 On the current version, each skill's test outputs meet their grader assertions.
- AC-06 The user's grilling decisions are reflected in the skill text.
- AC-07 Each skill has standalone vs orchestrated behavior and a Handoff block (handoff §19.2/19.3), a language rule and failure handling.
- AC-08 The bundled scripts (diagram-this render/inspect, screen-play check) work, and their checks catch faults.

## Evidence
Every item is in `evidence/` and was collected on 2026-12-01.
- E-01 Inventory — `E-01-inventory.txt` — python parse of handoff §9 vs `skills/`, frontmatter checks — Executed.
- E-02 Plugin validation — `E-02-plugin-validate.txt` — `claude plugin validate .` re-run after the README/registry edits; exit 0, "passed with warnings" (LICENSE, icon) — Executed.
- E-03 Test-case structure — `E-03-eval-cases.txt` — 20 skills × 2 cases, all well-formed (prompt.md, case.yaml, graders), 6–9 graders each — Inspected.
- E-04 Required sections — `E-04-skill-rules.txt` — grep counts per SKILL.md plus gate-rule lines — Inspected.
- E-05 Scripts re-executed — `E-05-scripts-rerun.txt` — render.py on 2 specs: 0 errors, well-formed XML. Negative control with an injected overlap: exit 1. check.py on 2 prototypes: 0 errors — Executed.
- E-06 Grading — `E-06-grading-summary.txt` + `grading/*.json` (41 files) — independent grader subagents scored all 40 iteration-1 outputs: 150/151 assertions pass. The one failure is get-it-done/onboarding-process-doc ("summary lists acceptance criteria"); that output predates the skill fix — Executed (grading of executed test runs).
- E-06b Re-run — `E-06b-rerun.txt`, `E-06b-get-it-done-rerun-response.md` — the failing case re-run on the current SKILL.md: 3/3. Current-version total: 151/151 — Executed.
- E-07 Grilling — `E-07-grilling-transcript.txt` — parse of the session transcript: 24 AskUserQuestion calls, 93 questions, all in Thai with English tech terms, all with recorded answers. Every one of the 20 skills has ≥3 questions (use "Coverage v2"; the first table is superseded). Skill tool invocations: grilling and skill-creator once each, at the start — Executed (transcript parse).
- E-04b Section content — `E-04b-standalone-handoff-sections.md` — verbatim text of every skill's "Standalone vs orchestrated" section, each with its `### Handoff` block (20/20 found); lazy-mode's execution/handoff section is shown instead — Inspected (full text, not counts).
- E-05b check.py negative controls — `E-05b-checkpy-negative.txt`, `E-05b-inject.py` — 4 faults (missing screen, unknown action, missing modal, unfilled placeholder) injected into a copy of a passing prototype: each gives 1 error and exit 1. The first injection attempt landed in an HTML comment, was caught, and was redone — Executed.
- E-06c Re-run of the edited skills — `E-06c-rerun-edited-skills.txt` + `grading/*__iteration-2.json` — all 8 cases of lets-find-out, figure-it-out, make-a-plan and diagram-this re-run on the current SKILL.md and graded by 2 independent grader subagents: 34/34 (37/37 with the get-it-done re-run). The diagram graders re-ran render.py --check-only (0 errors). The language rule check on the case that originally failed it (English prompt, Thai input): 0% Thai, so the reply is English — Executed.
- E-08 Decisions in text — `E-08-decisions-in-skills.txt` — 27/27 user decisions found by grep. The negative check (AI Generation panel the user cut) finds 0 occurrences — Inspected.

## Known findings (disclose; jurors weigh them)
- KF-1 The grilling and skill-creator skills were each loaded once at loop start (E-07). Their process was then applied to every skill in the same session, without re-invoking the Skill tool per skill.
- KF-2 Skill-creator ran in the user-chosen quick mode: with-skill runs only, no baseline, no eval viewer, no description-optimization loop, no packaging. Formal grading.json files were produced only now, during verification (E-06). Test runs used Sonnet subagents.
- KF-3 The plugin was not installed during the tests. Subagents read SKILL.md by path, so the real `lazique-stack:` triggering and description matching were not exercised.
- KF-4 (resolved for round 2) Five skills received text edits after their first tests. All of their cases have now been re-run on the current text and graded (E-06b, E-06c). For the other 15 skills, SKILL.md was not edited after testing. The one exception is a file outside SKILL.md: `lazy-mode/references/registry.md` was reformatted by someone else (table alignment, 11:02) after lazy-mode's tests, and those 2 cases were not re-run.
- Round 1 of this jury voted FAIL 1–3 (`jury-round1.md`). The gaps it named — AC-05 stale results, AC-08 check.py fault detection, AC-07 grep-only — were addressed by E-06c, E-05b and E-04b.
- KF-5 lazy-mode has no "Standalone vs orchestrated" section, because it is the orchestrator and its direct invocation is the only mode (E-04).
- KF-6 Two grader judgment calls were scored as pass: break-it-down epics carry S/M/L instead of points (all stories use Fibonacci points), and no-plan CSV acceptance criteria are condensed (the markdown has the full Given/When/Then).
- KF-7 README.md and lazy-mode/references/registry.md were reformatted by someone else after the build; content was checked as intact. Validator warnings remain: no LICENSE (required for directory submission) and no icon.
