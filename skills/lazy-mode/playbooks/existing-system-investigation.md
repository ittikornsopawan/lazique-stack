---
id: existing-system-investigation
name: Existing System Investigation
version: 1.0.0
status: Approved
category: Analysis & Discovery
owner: LaziqueStack
created: 2026-12-01
updated: 2026-12-01
---

## Purpose
Understand how an existing system/process works and turn findings into usable documentation or requirements.

## Trigger
Use when: legacy/unknown system, onboarding, before changing something nobody fully understands.

## Inputs
Required: access to code/docs/logs/data (read-only). Optional: the question that matters most.

## Workflow
| # | Step | Type | Skill | Depends | Condition | Gate |
|---|------|------|-------|---------|-----------|------|
| 1 | Investigate | Skill (parallel by area if large) | lets-find-out | — | — | — |
| 2 | Synthesize requirements/current state | Skill | figure-it-out | 1 | if requirements or a change follows | — |
| 3 | Diagrams | Skill | diagram-this → diagram-what-if | 1 | if structure/flow is complex | diagram Pass |
| 4 | Data model | Skill | design-the-data | 1 | if the DB must be documented | — |
| 5 | Package findings | Delivery | wrap-it-up (if verified) or saved findings file | 1–4 | — | — |

## Outputs
Findings with verified facts / assumptions / unknowns, diagrams, current-state requirements.

## Exceptions
No access → list unknowns and the access needed; continue with what's reachable.

## Parameters
Depth (question-focused vs full map); areas to split into parallel investigations.

## Changelog
- 1.0.0 (2026-12-01) — starter playbook (handoff Example C)
