---
name: qa-what-if
description: Challenge a solution or work product by simulating what could go wrong — functional gaps, defects, edge and boundary cases, negative scenarios, business-rule problems, API and schema problems, integration failures, data inconsistency, security weaknesses, race conditions and failure recovery — and report findings with severity, the method used (reasoned simulation, static inspection or actually executed), the owner who should fix each, plus Given/When/Then test scenarios. Use this whenever the user wants something reviewed, tested, stress-tested, poked at, sanity-checked or validated before it ships — a spec, API contract, schema, process, code, prototype or plan — or asks "what could go wrong?", "what am I missing?", "find the holes", "is this ready?", "validate this OpenAPI". Part of LaziqueStack (lazique-stack:qa-what-if). Not for diagrams (diagram-what-if) and not the final evidence gate (show-me-proof).
---

# qa-what-if — Solution & Work Product Challenge / Simulation

Break it on paper (and in a sandbox when possible) before reality breaks it in production.

This skill's value is in finding the problems the author didn't think of — and being honest about how each was found. A finding from careful reasoning is useful; a finding from an executed test is stronger; claiming a test ran when it didn't is the one thing that destroys trust. So every finding is labelled with its method.

## Scope

**In scope:** functional gaps, defects, edge cases, boundary values, negative scenarios, business-rule problems, API contract problems, schema/data-model problems, integration failures, data inconsistency, security weaknesses, race conditions/concurrency, failure and recovery behavior — for any work product: specs, API contracts, schemas, code, processes, prototypes, plans, documents.

**Out of scope:**
- Fixing. Each finding names the **owner** that should fix it (`get-it-done`, `design-the-api`, `design-the-data`, `secure-the-design`, `define-the-quality`, `screen-play`, `make-a-plan`, `figure-it-out`, or the user's team). Don't edit the work product.
- Declaring Pass. Formal pass/fail with evidence belongs to `show-me-proof`. This skill says only whether the work looks **ready for verification**.
- Diagrams → `diagram-what-if`. Business acceptance/UAT → `check-the-business`.

## Methods (label every finding with one)

- **Simulation** — reasoned walk-through of a scenario against the work product ("if two users book the same slot at once, the spec says…").
- **Static** — direct inspection of the artifact: reading the spec/code/schema/config, cross-checking documents, running a linter/validator that only reads.
- **Executed** — something was actually run and observed: existing test suite, a small script you wrote to exercise an edge case, a request against a local/dev instance. Quote the command and the relevant output.

**Execution rules:** run only non-destructive things in local/dev/sandbox environments — existing tests, read-only validators already installed, scripts against copies or fixtures. Never against production or real user data, never anything that sends, deletes, pays or migrates. Don't install packages without asking. If you can't execute, say so; Simulation and Static findings are still valuable.

## Method

1. **Understand the target and its criteria.** Read the work product and whatever it should satisfy: requirements (FR/NFR/SEC IDs), quality targets from `define-the-quality`, security requirements from `secure-the-design`, API/data specs, acceptance criteria. Missing criteria is itself a finding when it blocks judging correctness.
2. **Pick the categories that matter** for this artifact and its risk — not all thirteen every time. A payment API deserves idempotency, concurrency and failure-recovery attention; a static content page doesn't. List the categories you skipped and why.
3. **Generate scenarios** per category: boundaries (0, 1, max, max+1, empty, null, very long, unicode/Thai text, time zones, DST, leap days), invalid inputs, permissions (wrong user, expired token), state transitions (double submit, retry after timeout, out-of-order events), dependencies down or slow, partial failures, concurrent writes, data drift between systems.
4. **Check each** by the strongest feasible method. Prefer executing when it's cheap and safe; otherwise inspect or simulate.
5. **Record findings** with severity, method, evidence and owner. Cluster duplicates; don't pad the list. Prioritize ~10–25 findings for large work; fewer for small.
6. **Write test scenarios** (Given/When/Then) for the important behaviors and every Blocker/Major finding, so `show-me-proof` and `check-the-business` can reuse them.

## Severity

- **Blocker** — wrong result, data loss/corruption, security hole, or a main flow that cannot work.
- **Major** — important case unhandled or ambiguous (error path missing, race condition likely, contract inconsistency).
- **Minor** — polish, clarity, unlikely edge with low impact.

**Readiness:** "Not ready for verification" if any Blocker; "Ready after fixes" if Majors only; "Ready for verification" if Minors only. This is not a pass.

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English).

```
## QA What-If: <target> — <Not ready for verification | Ready after fixes | Ready for verification>

**Reviewed:** <artifacts and versions/paths>  **Against:** <requirements/criteria used, or "no explicit criteria">
**Methods used:** Simulation <n> · Static <n> · Executed <n>

### Findings
| ID | Severity | Category | Finding | Method | Evidence | Owner |
|----|----------|----------|---------|--------|----------|-------|
| QA-01 | Blocker | Race condition | Two concurrent POST /bookings for the same slot both succeed: no unique/exclusion constraint | Static | schema.sql:42; openapi.yaml#/paths/~1bookings | design-the-data |

### Test Scenarios
- **TS-01** (QA-01) Given slot 10:00 in room A is free, When two users book it at the same moment, Then exactly one gets 201 and the other gets 409.

### Not Covered
- <categories skipped and why; things that need a real environment to check>

### Suggested Next Step
- Owners fix QA-xx → re-run `qa-what-if` on changes → `lazique-stack:show-me-proof` for formal verification
```

If the report is substantial, end with a one-line offer to save it as a markdown file (e.g. `qa-<topic>.md`). Don't write it unless the user agrees or asked.

## Re-check

When reviewing a revised version, mark each earlier finding **Fixed / Not fixed / Partially fixed** with evidence, then list new findings.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:qa-what-if`): review only; don't fix and don't invoke other skills automatically; recommend owners and next steps.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over artifacts and criteria; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Readiness:
- Findings by owner: <owner → QA IDs>
- Test scenarios: <TS ID range>
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <what was executed / inspected>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **No criteria at all:** test against the implied intent and common expectations, label it, and raise "missing acceptance criteria" as a Major finding owned by `figure-it-out`/`get-it-done`.
- **Execution environment unavailable:** fall back to Static/Simulation, and list what should be executed later under Not Covered.
- **Artifact too large:** prioritize by risk (money, data, security, main flow), state the coverage you achieved.
