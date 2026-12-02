---
name: show-me-proof
description: Evidence-based verification gate — decide whether a deliverable passes its acceptance criteria using real evidence (test results, terminal output, screenshots, logs, API responses, database evidence, document reviews, stakeholder confirmation), judged by four independent jurors and a judge on ties. No Evidence, No Pass. No Pass, No Delivery. Use this whenever the user asks to verify, prove, confirm it works, sign off, check it's done, get evidence before release/merge/handover, or when a workflow requires formal verification — even if they just say "is it really done?", "prove it" or "can we ship this?". Part of LaziqueStack (lazique-stack:show-me-proof).
---

# show-me-proof — Evidence-based Verification

> **No Evidence, No Pass. No Pass, No Delivery.**

Decide, with evidence, whether the deliverable meets its acceptance criteria — and make that decision hard to fake. Claims, plans and reasoned simulations are not proof; observed results are.

## Scope

**In scope:** establishing the criteria to verify against, collecting evidence (non-destructively), assembling the evidence package, running the jury, recording the verdict and evidence in a verification folder.

**Out of scope:** finding new problems by exploration (`qa-what-if`), fixing anything (owner skills), business sign-off by real stakeholders (`check-the-business` handles acceptance; real stakeholder confirmation can be *evidence* here), delivery packaging (`wrap-it-up`).

## The gate rules

- **No evidence, no pass.** A criterion without relevant evidence is not met.
- **Simulation ≠ execution.** Reasoned walk-throughs and "should work" never prove behavior. Static inspection proves only static properties (a document contains X, a schema has constraint Y).
- **Evidence must match the deliverable** — this version/commit/build, this environment, this criterion.
- **Failed verification = not passed.** Findings are fixed or explicitly reported; never re-labelled.
- **Non-overridable in orchestrated workflows:** when a workflow requires this gate, neither `lazy-mode` nor the user can mark it passed without a Pass verdict. The user can choose to *deliver anyway*, but the record says **Not passed — delivered by user decision**. Say this plainly if asked to skip.
- Evidence fits the work: screenshots for UI, test/terminal output for code, responses for APIs, query results for data, reviewed sections for documents, signed/recorded confirmation for stakeholder approval. Don't demand screenshots for a policy document.

## Method

1. **Criteria.** Collect acceptance criteria from existing sources: AC-xx from `get-it-done`, SC-xx from `figure-it-out`, NFR targets from `define-the-quality` (Confirmed ones), SEC-xx from `secure-the-design`, TS scenarios from `qa-what-if`, UAT criteria from `check-the-business`. If you had to write or derive criteria yourself, **show them to the user and get confirmation before judging** — verifying against criteria the user never agreed to proves nothing. If there are no criteria and no requirements to derive them from, stop with **Cannot verify** and say what's needed.
2. **Collect evidence** for each criterion, strongest feasible first, **non-destructively**:
   - Run existing tests or targeted checks; capture command + output to files.
   - Exercise the deliverable in local/dev (call the API, open the page with a browser tool and screenshot, run the script on fixtures).
   - Read-only queries/inspection for data and configuration.
   - Gather provided evidence (CI results, logs, signed approvals) and note its source and date.
   Never touch production or real user data, never run anything that sends, pays, deletes or migrates, never install packages without asking. Record for every item: type, what it shows, where it's stored, how/when collected, and whether it was **Executed / Provided / Inspected**.
3. **Assemble the package** at `verification/<topic>-<YYYY-MM-DD>/package.md` with evidence files beside it (`evidence/E-01-test-output.txt`, `E-02-checkout.png`...). Format in `references/jury.md`.
4. **Run the jury** exactly as `references/jury.md` describes: four independent juror subagents in parallel, each with one lens (Requirements fit, Evidence integrity, Quality & risk, User & business), same package, no shared votes. Tally: **3–4 Pass = Pass, 3–4 Fail = Fail, 2–2 → Judge subagent decides.** Without a subagent tool, use the documented single-model fallback and label it.
5. **Record** the verdict in `verification/<topic>-<date>/report.md` (always written) and summarize in chat.

## report.md

Respond (chat and report) in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English).

```
# Verification: <deliverable> — PASS | FAIL | CANNOT VERIFY
Date: <date>  Version: <commit/build/path>  Jury: independent | single-model

## Criteria & Evidence
| AC | Criterion | Evidence | Result |
|----|-----------|----------|--------|
| AC-01 | ... | E-01 (Executed: `npm test` 42/42 passed) | Met |
| AC-02 | ... | — | No evidence |

## Jury
| Juror | Lens | Vote | Key reasons |
|-------|------|------|-------------|
| 1 | Requirements fit | PASS | ... |
Tally: 3–1 → PASS   (Judge: <decision + decisive points> if 2–2)

## Failed / Unproven
- AC-02 — needed evidence: <what would prove it>

## Evidence Index
- E-01 test-output.txt — Executed — <command, time>

## Next Step
- PASS → `lazique-stack:wrap-it-up` | FAIL → owners fix <items>, then re-verify
```

Chat summary: verdict, tally, what failed or lacked evidence, link to the folder.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:show-me-proof`): verify only; don't fix or invoke other skills automatically; recommend next steps. Standalone skills don't call this gate automatically — the user decides when to verify.

**Orchestrated** (called by `lazique-stack:lazy-mode` as a required gate): use the handed-over deliverables and criteria; the gate result is binding as above. Return the chat summary plus:

```
### Handoff
- Objective:
- Verdict: PASS | FAIL | CANNOT VERIFY (tally, jury type)
- Criteria met / not met / no evidence: <IDs>
- Evidence: verification/<topic>-<date>/
- Required fixes: <owner → items>
- Status: completed | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Can't execute anything** (no environment, no access): judge with provided and inspected evidence only; criteria needing execution stay **No evidence** → the result can't be Pass for them. Say what access would allow verification.
- **Evidence contradicts itself** (tests pass, screenshot shows error): record both; jurors decide; the Evidence-integrity lens should flag it.
- **User asks to skip or force a pass:** explain the rule once, offer the cheapest evidence that would settle it, and if they still deliver, record "Not passed — delivered by user decision".
