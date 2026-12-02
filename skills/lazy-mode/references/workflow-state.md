# Workflow state file

Path: `.lazique/workflows/<YYYYMMDD>-<short-name>.md` in the project. Create it for any workflow with 3+ steps or any Human Approval / verification gate; update it after every step so the work can resume in a new session. Small 1–2 step jobs don't need one.

```markdown
---
id: 20261201-quote-approval
name: Quote approval — solution design
status: Draft | Ready | Running | Waiting for Input | Waiting for Approval | Blocked | Failed | Completed | Cancelled
source_playbook: solution-design@1.0.0 | none (dynamic)
created: 2026-12-01
updated: 2026-12-01 14:20
---

## Objective
Goal: ...
Scope: in ... / out ...
Expected outcomes: ...
Completion criteria: ...

## Steps
| ID | Step | Type | Skill/Tool | Depends on | Condition | Gate | Status | Output |
|----|------|------|------------|------------|-----------|------|--------|--------|
| S1 | Analyze problem | Skill | figure-it-out | — | — | — | Completed | chat 14:02 (OBJ-01..02, FR-01..06) |
| S2 | API design | Skill | design-the-api | S1 | if API in scope | — | Skipped (no API) | — |
| S3 | Build | Skill | get-it-done | S1 | — | Plan approval | Waiting for Approval | — |
| S4 | QA ⇄ fix | Iteration (max 2) | qa-what-if ⇄ owner | S3 | — | exit: no Blocker/Major | Pending | — |
| S5 | Verify | Verification Gate | show-me-proof | S4 | — | required | Pending | — |
| S6 | Deliver | Delivery | wrap-it-up | S5 PASS | — | — | Pending | — |

Step types: Skill · Tool · Decision · Condition · Parallel Group · Merge · Iteration · Human Approval · Verification Gate · Delivery.
Step statuses: Pending · Running · Completed · Skipped · Failed · Blocked · Waiting.

## Decisions
- 2026-12-01 D-01 <decision> — by user | by lazy-mode (small) | from user model F-xx — reason
- (changed) D-01 → D-04 on <date>: <old> → <new>, reason, affected steps

## Context carried forward
- Requirements: <IDs + where>  · Constraints · Assumptions · Terminology
- Deliverables so far: <paths>
- Verification: <path + verdict>

## Issues & Failures
- S4 attempt 1: QA found QA-01..03 (Blocker) → sent to get-it-done; attempt 2 ...

## Analytics (lightweight)
| Step | Skills/subagents used | Attempts | Approx. time | Tokens (if reported) |
|------|-----------------------|----------|--------------|----------------------|

## Next action
<exact next thing to do, so a new session can resume>
```

Keep it factual and short; link to deliverables rather than copying them in.
