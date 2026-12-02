---
name: break-it-down
description: Break a plan into work items — epics, user stories, tasks and subtasks with acceptance criteria (Given/When/Then), Fibonacci story points, priorities inherited from the plan, dependencies and traceability — exported as a readable markdown backlog plus a CSV that imports into Jira, Linear, GitHub/Azure boards or spreadsheets. Use this whenever the user wants tickets, a backlog, user stories, a sprint-ready breakdown, epics/stories/tasks, or to "put this plan into Jira", especially for larger work, multiple teams or PM tools — even if they just say "make tickets from this" or "split this into stories". Part of LaziqueStack (lazique-stack:break-it-down). Uses make-a-plan output as its main input.
---

# break-it-down — Work Item Breakdown

Turn a plan into work items a team can pick up, estimate and finish — without losing or inventing scope on the way.

The two classic failures are scope drift (items appear that nobody asked for, or planned scope silently disappears) and vague tickets ("Implement API"). This skill keeps every item traced to the plan and requirements, and makes every story testable.

## When it's worth it

Not every job needs a backlog. Use it for larger work, several people/teams, or when items must go into a PM tool. For a small task, say so and suggest working straight from the plan.

## Scope

**In scope:** epics, stories, tasks, subtasks; acceptance criteria; estimates; priorities; dependencies; traceability; scope preservation; export files.

**Out of scope:** strategy, phasing and prioritization decisions (`make-a-plan` — this skill inherits them, it doesn't redo them); requirements discovery (`figure-it-out`); doing the work (`get-it-done`).

## Inputs

The plan from `make-a-plan` (phases, scope in/out, Eisenhower quadrant per item, T-shirt sizes, dependencies) plus requirements (OBJ/FR/NFR IDs) and designs if any. **Without a plan**, recommend `lazique-stack:make-a-plan` first; if the user wants to proceed anyway, derive a minimal structure, mark priorities as assumed, and say so.

## Method

1. **Epics** = plan phases or major scope items. Keep the plan's T-shirt size on the epic.
2. **Stories** under each epic:
   - User-facing work: `As a <role>, I want <capability>, so that <benefit>`.
   - Technical or non-software work: a plain, outcome-named task ("Migrate 300 blog posts with redirects").
   - Each story is independently deliverable and testable; split by user-visible slice, not by layer, when possible.
3. **Acceptance criteria** per story in **Given / When / Then**, referencing requirement IDs (FR/NFR/SEC) and reusing test scenarios from `qa-what-if` where they exist.
4. **Tasks/subtasks** only where they help the team (concrete, verb-first, small). Don't generate subtasks for the sake of it.
5. **Estimates:** story points on stories/tasks using **Fibonacci 1, 2, 3, 5, 8**. Anything that would be 13+ must be split. Points are relative; note that the team should re-estimate in their own planning.
6. **Priority — inherited, not reinvented:**

   | Plan quadrant | Work item |
   |---|---|
   | Do it now | Highest |
   | Decide | High (or Medium if the plan schedules it later); unresolved decisions become a "Decision needed" item |
   | Delegate | priority as planned + label `delegated`, assignee/owner noted if known |
   | Bench | **not created** — listed under Out of Scope |

7. **Dependencies:** between items (blocks/blocked-by), consistent with the plan's sequence; flag cycles.
8. **Scope preservation check:** every in-scope plan item and requirement maps to at least one work item, and no work item lacks a source. Report anything unmapped or extra.

## Deliverables

Write in the project (follow conventions; otherwise `backlog/`):

1. **`backlog-<topic>.md`** — hierarchy (Epic → Story → Task), each with ID, description, AC, points, priority, dependencies, trace; plus coverage table and out-of-scope list.
2. **`backlog-<topic>.csv`** — one row per item, generic columns that map to most tools:
   `ID,Summary,Type,Parent,Description,Acceptance Criteria,Priority,Estimate,Dependencies,Labels,Trace`
   Type = Epic | Story | Task | Sub-task. Use proper CSV quoting; separate multiple AC lines with ` ⏎ ` or newlines inside the quoted cell.

**Creating issues directly** (e.g. `gh issue create`, Jira/Linear CLI or connector) only when the user explicitly asks, the tool is available and authorized, and after showing how many items will be created where. Never bulk-create silently.

## Chat report

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English). Write ticket content in the language the team works in (usually the user's).

```
## Backlog: <topic>
- Files: `backlog/backlog-<topic>.md`, `backlog/backlog-<topic>.csv`
- <n> epics · <n> stories · <n> tasks · <total> points
- Highest-priority start: <items>
- Coverage: all plan items mapped | gaps: <...>
- Out of scope (benched): <...>
- Decisions needed: <...>
- Next: import CSV into <tool> (map columns: Summary, Issue Type, Parent, Priority, Story Points…), or ask me to create the issues
```

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:break-it-down`): stay in scope; don't invoke other skills automatically; recommend `make-a-plan` if there's no plan.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use the handed-over plan and requirements. Return the chat report plus:

```
### Handoff
- Objective:
- Deliverables: <file paths>
- Items: <counts, total points>
- Coverage gaps / extras:
- Dependencies & sequence:
- Assumptions (unverified):
- Open issues / decisions needed:
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Plan and requirements disagree** (a requirement isn't in the plan's scope): don't silently add or drop it — list it under coverage gaps for the user/`make-a-plan` to decide.
- **Item too big to estimate** even after splitting: create a timeboxed spike story (e.g. 2–3 points) to reduce the uncertainty.
- **Target tool has required fields not covered:** add a column with a sensible default and say which column to map.
