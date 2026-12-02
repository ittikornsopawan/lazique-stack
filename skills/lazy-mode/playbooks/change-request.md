---
id: change-request
name: Change Request
version: 1.0.0
status: Approved
category: Planning & Management
owner: LaziqueStack
created: 2026-12-01
updated: 2026-12-01
---

## Purpose
Apply a change to existing work safely: understand impact, update only what's affected, re-verify.

## Trigger
Use when: requirements, decisions or designs change after work exists; a new version must be compared to a baseline.

## Inputs
Required: the change (or new version) and the baseline. Optional: deliverables built on the baseline.

## Workflow
| # | Step | Type | Skill | Depends | Condition | Gate |
|---|------|------|-------|---------|-----------|------|
| 1 | Investigate affected parts | Skill | lets-find-out | — | if impact on existing system unclear | — |
| 2 | Compare & assess impact | Skill | wait-what-changed | — (1) | — | — |
| 3 | Approve change scope | Human Approval | user | 2 | if Breaking changes or scope grows | required then |
| 4 | Update affected deliverables | Skill(s) | owners named by step 2 (get-it-done, design-the-api, design-the-data, …) | 3 | only affected items | — |
| 5 | Challenge changes ⇄ fix | Iteration (max 2) | qa-what-if ⇄ owners | 4 | — | exit: no Blocker/Major |
| 6 | Re-verify | Verification Gate | show-me-proof | 5 | — | required |
| 7 | Deliver | Delivery | wrap-it-up → git-it-done | 6 PASS | git-it-done if in a repo and user authorizes | — |

## Outputs
Change impact report, updated deliverables (only affected), QA, verification, handoff/PR.

## Exceptions
Change invalidates earlier verification → re-verify affected criteria only, state which still stand.

## Parameters
Skip 1 when the change is document-only; parallelize step 4 by owner when independent.

## Changelog
- 1.0.0 (2026-12-01) — starter playbook (handoff Example D)
