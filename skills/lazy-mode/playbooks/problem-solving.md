---
id: problem-solving
name: Problem Solving
version: 1.0.0
status: Approved
category: Analysis & Discovery
owner: LaziqueStack
created: 2026-12-01
updated: 2026-12-01
---

## Purpose
Understand a problem, find its real cause and deliver a verified solution.

## Trigger
Use when: something is going wrong or a need is unclear and the user wants it solved, not just analyzed.
Don't use when: the problem and solution are already clear (go straight to get-it-done) or the user only wants analysis (figure-it-out alone).

## Inputs
Required: problem description. Optional: existing system/docs, constraints, deadline.

## Workflow
| # | Step | Type | Skill | Depends | Condition | Gate |
|---|------|------|-------|---------|-----------|------|
| 1 | Investigate current state | Skill | lets-find-out | — | if an existing system/process must be understood | — |
| 2 | Analyze problem & root cause | Skill | figure-it-out | 1 | — | — |
| 3 | Plan | Skill | make-a-plan | 2 | if more than a few steps or a deadline | Plan approval if large |
| 4 | Build solution | Skill | get-it-done | 2/3 | — | — |
| 5 | Challenge ⇄ fix | Iteration (max 2) | qa-what-if ⇄ owner | 4 | — | exit: no Blocker/Major |
| 6 | Verify | Verification Gate | show-me-proof | 5 | if formal verification required or risk ≥ Medium | required when set |
| 7 | Deliver | Delivery | wrap-it-up | 6 PASS | if verified | — |

## Outputs
Analysis (problem, root cause, requirements), solution deliverable, QA report, verification (if run), handoff.
Completion: root cause addressed; success criteria met with evidence when verified.

## Exceptions
Root cause unprovable → deliver analysis with competing hypotheses and the cheapest test to decide. QA loop exceeds 2 attempts → escalate to user with options.

## Parameters
Skip step 1 for greenfield; skip 3 for small fixes; add secure-the-design / define-the-quality as parallel steps after 2 when sensitive data or quality targets matter.

## Changelog
- 1.0.0 (2026-12-01) — starter playbook (handoff Example A)
