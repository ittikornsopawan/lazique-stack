# Playbook format & lifecycle

A playbook is a reusable workflow blueprint — not a skill. Bundled starters live in `<lazy-mode>/playbooks/` (status Approved). User playbooks live in `.lazique/playbooks/` (project) or `~/.lazique-stack/playbooks/` (user). Project overrides user, user overrides bundled when IDs match.

## File format

```markdown
---
id: solution-design
name: Solution Design
version: 1.0.0            # semver: patch = wording, minor = optional step/param, major = changed core flow
status: Draft | Reviewed | Approved | Active | Improved | Retired
category: Design & Creation
owner: <user/team>
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

## Purpose
Goal · problem it solves · expected result · scope of use

## Trigger
Use when … · Good fit … · Don't use when … · Required context …

## Inputs
Required · Optional · Constraints · Existing resources

## Workflow
| # | Step | Type | Skill/Tool | Depends | Condition | Parallel group | Gate |
Iterations (goal, exit criteria, max attempts, escalation) · Approval gates

## Outputs
Deliverables · Completion criteria · Evidence requirements · Handoff info

## Exceptions
Failure conditions · Retry strategy · Alternative paths · Escalation · Human intervention

## Parameters
Variables · Optional steps · Domain context · Customization rules

## Changelog
- 1.0.0 (YYYY-MM-DD) — created from workflow <id>
```

## Lifecycle rules

- **Propose → confirm → Draft.** After a workflow worth reusing (repeatable pattern, clear steps, would save effort next time, materially different from existing playbooks), *propose* a playbook. Write it as **Draft** only after the user confirms. Never save silently.
- **Draft → Active/Approved** only when the user explicitly approves it. Never present a Draft as an approved standard.
- **Improve:** propose changes based on evidence (steps skipped every time, repeated QA findings, frequent failures, rework). On user approval: bump version, add a Changelog line, and move the previous file to `playbooks/retired/<id>@<old-version>.md` (enables rollback).
- **Retire:** move to `retired/` with status Retired and a reason, on user approval.
- Keep three things separate: execution-specific changes (only in this workflow's state file), proposed improvements, approved updates.
- Prefer parameters/optional steps over creating a near-duplicate playbook.
