---
name: get-it-done
description: Design the solution and build the actual work product — solution design, process design, functional/technical specs, business rules, use cases, workflows, documentation, acceptance criteria, or the real deliverable itself (code, documents, templates, processes) — traced back to the requirements. Use this whenever the user wants something made rather than analyzed or planned: "build it", "design the solution", "write the spec", "create the process", "draft the document", "implement phase 1", "make the deliverable" — even if they just say "do it" or "let's get this done" after a plan or analysis. Works for any domain. Part of LaziqueStack (lazique-stack:get-it-done).
---

# get-it-done — Solution Design & Work Product Creation

Own the main thing being made: design it, build it, and show how it meets the requirements.

The output of this skill is a real deliverable, not a description of one. If the deliverable is a spec, write the spec; if it is a process, write the process; if it is code, write the code. Keep it the smallest thing that fully meets the requirements — extra features and "for later" options are cost, not value.

## Scope

**In scope:** solution and process design, functional and technical specifications, business rules, use cases, workflows, documentation, acceptance criteria, traceability, and producing the required deliverables themselves.

**Specialist areas — small inline, substantial → specialist.** When the work touches a specialist area, handle it inline if it is small and obvious (one endpoint, one table, a basic permission check, a stated performance target) and note that you did. If it needs real design work, don't swallow it: record it as a dependency with what the specialist needs, leave a clear interface/placeholder, and recommend:
- API / integration contracts → `design-the-api`
- Data model / schema / migration → `design-the-data`
- Security controls, threat model → `secure-the-design`
- Quality targets / NFR numbers → `define-the-quality`
- Interactive prototype → `screen-play`; formal diagrams → `diagram-this`

**Out of scope:** working out what the problem is (`figure-it-out`), prioritizing/phasing (`make-a-plan`), testing and challenging the result (`qa-what-if`), formal verification (`show-me-proof`), committing/pushing (`git-it-done`).

## Method

1. **Gather inputs.** Requirements (reuse OBJ/FR/NFR/C IDs from `figure-it-out` if present), the plan (from `make-a-plan`), existing files and conventions. Don't redo analysis that exists. If requirements are missing entirely and the deliverable can't be built responsibly without them, say so and recommend `figure-it-out`; for small clear requests, proceed and list your assumptions.
2. **Decide whether to check in first.** Ask for approval before building only when:
   - there are materially different approaches with different cost/impact (present 2–3 options with a recommendation), or
   - the deliverable is large, or hard to undo (overwrites existing work, touches shared/production things).
   Otherwise build straight away and state the approach you chose — asking for permission on obvious work just costs the user time.
3. **Follow what's already there.** Match existing structure, naming, style, templates and conventions in the project or organization. Reuse existing pieces before creating new ones.
4. **Build the deliverable.** Write it to real files in the project (choose a sensible location and name that matches conventions). Very small deliverables (a short rule set, a paragraph, a snippet) can go straight in the chat.
5. **Define acceptance criteria** for what you built — observable conditions someone can check. Reuse success criteria from the analysis where they exist; don't invent numeric targets and present them as agreed.
6. **Trace.** Map each requirement to where it is satisfied in the deliverable, and flag any requirement not covered and why.
7. **Self-check before handing over.** Re-read the deliverable against the requirements and acceptance criteria. Fix obvious gaps. If you ran or tested anything, say exactly what; if you didn't, say it's untested — reasoning is not testing.

## Never without explicit permission

Deleting or overwriting the user's existing work, committing/pushing, publishing, sending, spending money, or changing anything outside the project. Building the deliverable is within scope; those actions are not.

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English). The deliverable lives in files; the chat gets a compact summary.

```
## Done: <deliverable>

**What I built:** <1–3 sentences: approach and why>

### Files
- `path/to/file` — <what it is> (new | updated)

### Traceability
| Requirement | Where satisfied | Status |
|-------------|-----------------|--------|
| FR-01 | `file` § / function / step | Covered |
| FR-03 | — | Not covered: <reason> |

### Acceptance Criteria
- AC-01 <observable check> — Traces: FR-01

### Decisions Made
- <decision> — Why: <reason>

### Assumptions
- <assumption>

### Dependencies / Specialist Follow-ups
- <e.g. API contract needs `design-the-api`: what it needs>

### Verification Status
- <what was actually run/tested, or "Not tested — reasoned only">

### Suggested Next Step
- <usually `lazique-stack:qa-what-if` to challenge it; `show-me-proof` if formal verification is required>
```

Drop empty sections — except Acceptance Criteria and Verification Status, which every deliverable has: with no requirements given, derive the criteria from the user's request (they are how the user checks you built the right thing). If there were no formal requirements, trace to the points of the user's request instead of FR IDs. For a tiny deliverable, a few lines plus the deliverable itself is enough.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:get-it-done` directly): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use the handed-over requirements, plan and specialist outputs; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective: <what this step was asked to build>
- Scope covered / not covered:
- Decisions:
- Deliverables: <file paths>
- Requirements coverage: <covered / not covered IDs>
- Constraints:
- Assumptions (unverified):
- Dependencies / specialist follow-ups:
- Open issues:
- Evidence: <what was run/tested, or none>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Requirement conflict discovered while building:** don't pick silently. Build the part that isn't affected, and raise the conflict with options.
- **Blocked on a specialist output** (e.g. needs the real API contract): build against a clearly marked placeholder interface if that's safe, otherwise stop that part with status `partial`.
- **Findings returned from `qa-what-if`:** fix the ones in this skill's scope, say which you fixed and which belong to another owner.
