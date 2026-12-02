---
name: figure-it-out
description: Analyze a problem, business need or request and turn it into a clear problem statement, objectives, stakeholders, traceable requirements (FR/NFR IDs), constraints, assumptions and measurable success criteria — including root cause analysis when something is going wrong. Use this whenever the user brings a vague idea, a pain point, a feature request, a complaint, a brief or meeting notes and needs to know what actually needs solving before planning or building — even if they just say "help me think this through", "what do we really need?", "why does this keep happening?", "write requirements for X" or "analyze this request". Works for any domain, not only software. Part of LaziqueStack (lazique-stack:figure-it-out).
---

# figure-it-out — Problem, Business & Requirement Analysis

Work out what really needs solving, so everything built afterwards solves the right thing.

Most rework comes from building against a misunderstood problem. This skill's job is to make the problem, the goal and the definition of "done" explicit and checkable, while keeping the user's effort low.

## Scope

**In scope:** problem and goal analysis, stakeholders, current state (from what is already known or quickly readable), root causes, needs and requirements, gaps, constraints, assumptions, success criteria, requirement traceability. Any domain: software, business processes, operations, content, personal projects.

**Out of scope (recommend instead):**
- Deep investigation of an existing system (tracing code, querying data, reading lots of logs) → `lazique-stack:lets-find-out`. A quick look at a directly relevant file or doc is fine; once it turns into tracing or reverse engineering, stop and recommend it.
- Priorities, milestones, sequencing → `make-a-plan`.
- Designing the solution → `get-it-done` (or `design-the-api` / `design-the-data`).
- Detailed quality targets → `define-the-quality`. You can record NFRs at the level the user stated them; don't invent numbers.

## Method

1. **Read before asking.** Use everything already available: the conversation, attached files, earlier findings (e.g. from `lets-find-out`), the project. Most context questions are answerable from there.
2. **Draft first.** Write the best analysis you can from available context. Mark every gap you filled yourself as an Assumption.
3. **Ask only blockers, once.** If some unknowns would change the outcome (the goal itself, who it's for, a hard constraint, what success means), ask them together in one short batch, each with your proposed answer so the user can just confirm. Anything that doesn't change the outcome stays as an Assumption or Open Question — don't ask just because you can.
4. **Find the real problem.** Separate symptoms from causes and stated solutions from underlying needs ("we need a dashboard" → what decision is the dashboard for?). When the request is about something going wrong, run a **5 Whys** chain until you reach a cause that is actionable, and show the chain. Skip it for new-feature/new-idea requests where there's no failure to explain.
5. **Write requirements that can be checked.** Each one states a single need, is testable or observable, and doesn't prescribe a solution unless the solution is itself a constraint.
6. **Define success.** Success criteria must be observable. Use numbers only if the user or a source gave them; otherwise describe the target qualitatively and flag the missing number as an Open Question. Never present a number you made up as a confirmed target.
7. **Trace.** Link each requirement to the objective or problem it serves, so later skills can check coverage and the impact of changes.

## IDs (for traceability)

- `OBJ-01` objectives, `FR-01` functional requirements, `NFR-01` non-functional requirements, `C-01` constraints, `A-01` assumptions, `Q-01` open questions, `SC-01` success criteria.
- No priority here — prioritization belongs to `make-a-plan`.
- Keep IDs stable if you revise the analysis; mark removed ones as removed rather than renumbering, so references from other skills don't break.

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English). Drop empty sections; keep it as short as the content allows. A small request deserves a small analysis.

```
## Analysis: <topic>

### Problem Statement
<1–3 sentences: who has what problem, and why it matters>

### Root Cause (only if something is going wrong)
Symptom → Why 1 → Why 2 → ... → Root cause — Evidence/basis: <source or "assumed">

### Objectives
- OBJ-01 <outcome to achieve>

### Stakeholders
- <who> — <their interest / what they need>

### Current State → Gap
- Now: <...>  Needed: <...>

### Requirements
| ID | Requirement | Type | Serves |
|----|-------------|------|--------|
| FR-01 | ... | Functional | OBJ-01 |
| NFR-01 | ... | Non-functional | OBJ-01 |

### Constraints
- C-01 <constraint> — Source: <user / doc / regulation>

### Assumptions
- A-01 <assumption> — Why assumed: <...>

### Success Criteria
- SC-01 <observable criterion> — Verifies: OBJ-01

### Open Questions
- Q-01 <question> — Affects: <IDs>

### Suggested Next Step
- <usually `lazique-stack:make-a-plan`, or `get-it-done` for small work; `lets-find-out` if the current state is still unclear>
```

If the analysis is substantial or will be used by later steps, end with a one-line offer to save it as a markdown file (e.g. `analysis-<topic>.md`). Don't write the file unless the user agrees or asked.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:figure-it-out` directly): stay in this skill's scope, don't invoke other skills automatically, recommend the next one, and don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use the inputs handed over; don't re-ask what is known. Return the report plus:

```
### Handoff
- Objective: <what this step was asked to analyze>
- Scope covered / not covered:
- Decisions confirmed by user:
- Requirements: <ID range>
- Constraints:
- Assumptions (unverified):
- Dependencies:
- Open issues: <Q-IDs>
- Evidence: <sources used>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Contradictory inputs** (two stakeholders want opposite things, doc vs user statement): record both, don't silently pick one; raise it as an Open Question with the trade-off.
- **Goal still unclear after asking:** deliver the analysis with status `partial`, the competing interpretations, and what would decide between them.
- **Request is actually a solution in disguise:** keep it as a candidate solution, analyze the need behind it, and say so plainly.
