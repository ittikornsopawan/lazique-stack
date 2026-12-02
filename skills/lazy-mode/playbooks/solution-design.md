---
id: solution-design
name: Solution Design
version: 1.0.0
status: Approved
category: Design & Creation
owner: LaziqueStack
created: 2026-12-01
updated: 2026-12-01
---

## Purpose
Design a solution that fits requirements and constraints, with specialist designs where relevant, QA and verification.

## Trigger
Use when: the user wants a solution designed/built (system, feature, process). Don't use for pure investigation or a one-file change.

## Inputs
Required: goal/requirements or problem context. Optional: constraints, existing resources, brand/design system.

## Workflow
| # | Step | Type | Skill | Depends | Condition | Parallel group | Gate |
|---|------|------|-------|---------|-----------|----------------|------|
| 1 | Analyze | Skill | figure-it-out | — | skip if requirements already confirmed | — | — |
| 2 | Plan | Skill | make-a-plan | 1 | — | — | Plan approval if large |
| 3a | Quality targets | Skill | define-the-quality | 1 | if NFRs matter | P1 | — |
| 3b | Security design | Skill | secure-the-design | 1 | if sensitive data/auth/money | P1 | — |
| 4 | Data design | Skill | design-the-data | 2 | if data changes | — | — |
| 5 | API design | Skill | design-the-api | 2 (4) | if APIs/integrations | — | — |
| 6 | Build solution | Skill | get-it-done | 2–5 | — | — | — |
| 7a | Prototype | Skill | screen-play | 6 | if UI flow needs validating | P2 | — |
| 7b | Diagrams | Skill | diagram-this → diagram-what-if | 4/5/6 | if formal diagrams needed | P2 | diagram Pass |
| 8 | Challenge ⇄ fix | Iteration (max 2) | qa-what-if ⇄ owners | 6–7 | — | — | exit: no Blocker/Major |
| 9 | Verify | Verification Gate | show-me-proof | 8 | — | — | required |
| 10 | Deliver | Delivery | wrap-it-up | 9 PASS | — | — | — |

## Outputs
Solution design + specs, specialist designs, QA findings, verification folder, handoff.

## Exceptions
Specialist conflict (API vs data) → resolve between owners before step 6, record decision. Verification fails → back to owners, re-verify.

## Parameters
Steps 3–5 and 7 are conditional; add check-the-business before 10 when business sign-off is required.

## Changelog
- 1.0.0 (2026-12-01) — starter playbook (handoff Example B)
