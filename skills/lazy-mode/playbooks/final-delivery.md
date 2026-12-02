---
id: final-delivery
name: Final Delivery
version: 1.0.0
status: Approved
category: Delivery & Operations
owner: LaziqueStack
created: 2026-12-01
updated: 2026-12-01
---

## Purpose
Take finished work through verification, optional business acceptance, handover and PR.

## Trigger
Use when: the user says the work is done and wants it delivered/handed over/shipped.

## Inputs
Required: deliverables and their acceptance criteria. Optional: stakeholders for UAT, git repo.

## Workflow
| # | Step | Type | Skill | Depends | Condition | Gate |
|---|------|------|-------|---------|-----------|------|
| 1 | Final challenge | Skill | qa-what-if | — | if no recent QA on this version | — |
| 2 | Business acceptance | Skill + Human Approval | check-the-business | 1 | if business sign-off required | stakeholders' real results |
| 3 | Verify | Verification Gate | show-me-proof | 1 (2) | — | required, non-overridable |
| 4 | Handover | Delivery | wrap-it-up | 3 PASS | — | — |
| 5 | Commit & PR | Skill | git-it-done | 4 | if in a git repo and user authorized commit/push | PR needs PASS |

## Outputs
Verification folder, acceptance report (if any), handoff document, PR.

## Exceptions
Verification FAIL → back to owners; do not deliver. Stakeholders pending → wait (status Waiting for Approval), resume later from the state file.

## Parameters
Skip 2 for internal work without business sign-off; skip 5 outside git.

## Changelog
- 1.0.0 (2026-12-01) — starter playbook
