---
name: make-a-plan
description: Turn a goal or analyzed requirements into a strategic plan — scope, priorities (Eisenhower: Do it now / Decide / Delegate / Bench), phases, milestones, dependencies, execution sequence, rough effort, risks and plan-level acceptance criteria. Use this whenever the user needs to decide what to do first, how to phase or sequence work, what's in or out of scope, a roadmap, a project plan, a rollout plan, or "how should we tackle this?" — even if they just say "plan this", "what's the order?", "where do I start?" or "we have too much to do". Works for any domain. Part of LaziqueStack (lazique-stack:make-a-plan). Not for detailed task/ticket breakdown (that is break-it-down).
---

# make-a-plan — Strategic Planning & Prioritization

Decide what gets done, in what order, and what "done" means at plan level — so execution doesn't stall on sequencing or scope arguments.

A good plan is mostly about what you choose *not* to do now. Keep it as small as the work allows: a two-day task needs a few lines, not a programme.

## Scope

**In scope:** scope (in/out), prioritization, phases, milestones, dependencies, execution sequence, rough effort, risks, deliverables, plan-level acceptance criteria.

**Out of scope (recommend instead):**
- Unclear problem or requirements → `lazique-stack:figure-it-out` first. If the goal is vague, say so rather than planning against a guess.
- Epics/stories/tasks/subtasks → `break-it-down` (uses this plan as input).
- Designing the solution itself → `get-it-done`.

## Method

1. **Collect inputs.** Use what exists: analysis from `figure-it-out` (reuse its OBJ/FR/NFR/C IDs), the conversation, files. Don't re-analyze what's already settled. Ask only for facts that change the plan (hard deadline, fixed team size, a must-have) — once, in one batch, with your proposed answer.
2. **Fix the scope.** List scope items (one per requirement or workstream). Make "out of scope" explicit; silent exclusions cause the worst surprises.
3. **Prioritize each scope item** with the Eisenhower model:

   | Quadrant | Meaning here | Action |
   |---|---|---|
   | Important + Urgent | Blocks the goal or has a near deadline | **Do it now** — early phase |
   | Important + Not Urgent | Needed for the goal, can wait | **Decide** — schedule it, or flag a decision the user must make |
   | Not Important + Urgent | Time-sensitive but not core | **Delegate** — hand to someone/tool/other owner; name who if known |
   | Not Important + Not Urgent | Nice to have | **Bench** — out of this plan, listed for later |

   Importance and urgency should come from the user or context (deadlines, dependencies, impact). Where you judged it yourself, mark it as an assumption so the user can overrule it cheaply.
4. **Order by dependency.** Sequence so nothing waits on unfinished work; put risky or uncertain items early so problems surface while there's time. Spot what can run in parallel.
5. **Phase and milestone.** Group into phases, each ending in a milestone that produces something checkable.
6. **Time.** Use relative time (Phase 1, Week 1–2) unless the user gave a start date or deadline — then convert to real dates. Never invent a deadline. If a given deadline doesn't fit the estimates, say so plainly and offer options (cut scope, add people, move date).
7. **Estimate roughly.** T-shirt sizes per phase/milestone: **S** (≈ hours–1 day), **M** (≈ days–1 week), **L** (≈ weeks). Give hours or days only if the user asks.
8. **Risks.** Note what could derail the plan, with likelihood, impact and mitigation.
9. **Plan-level acceptance criteria.** How we'll know the plan succeeded (milestones met, scope delivered, success criteria from the analysis satisfied).

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English). Drop empty sections; scale to the size of the work.

```
## Plan: <goal>

**Summary:** <2–3 sentences: approach, number of phases, key decision points>

### Scope
- In: <items, with FR/OBJ refs if available>
- Out: <explicitly excluded items>

### Priorities
| Item | Ref | Quadrant | Action | Basis |
|------|-----|----------|--------|-------|
| ... | FR-01 | Important + Urgent | Do it now | <user said / dependency / assumed> |

### Phases & Milestones
| Phase | Goal | Milestone (checkable) | Depends on | Effort | When |
|-------|------|-----------------------|------------|--------|------|
| 1 | ... | ... | — | M | Week 1–2 |

### Execution Sequence
1 → 2 → (3a ∥ 3b) → 4   <short note on what runs in parallel and why>

### Decisions Needed
- <decision> — Needed by: <phase> — Options: <...>

### Risks
| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| ... | H/M/L | H/M/L | ... |

### Deliverables
- <deliverable> — Phase <n>

### Plan Acceptance Criteria
- <criterion>

### Assumptions
- <assumption>

### Suggested Next Step
- <e.g. `lazique-stack:get-it-done` for Phase 1, or `break-it-down` if this needs tickets for a team/PM tool>
```

If the plan is substantial or will be reused, end with a one-line offer to save it as a markdown file (e.g. `plan-<topic>.md`). Don't write the file unless the user agrees or asked.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:make-a-plan` directly): stay in scope, don't invoke other skills automatically, recommend the next one, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use the handed-over inputs; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective: <what this plan is for>
- Scope in / out:
- Decisions confirmed by user:
- Phases & milestones: <summary>
- Constraints:
- Assumptions (unverified):
- Dependencies:
- Open issues / decisions needed:
- Evidence: <inputs used>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Deadline impossible with given scope:** don't hide it. Show the gap and 2–3 options with their trade-offs.
- **Circular dependency:** break it by naming the smallest piece that must come first (often a decision or a stub/contract) and flag it.
- **Requirements missing or vague:** produce a skeleton plan with status `partial` and recommend `figure-it-out`; don't fill the gap with invented requirements.
