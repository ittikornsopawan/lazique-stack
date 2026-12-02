---
name: wait-what-changed
description: Compare a baseline and an updated version of anything — requirements, specs, API contracts, schemas, code, processes, plans, documents or decisions — and explain what was added, modified, removed or unchanged, and what each change impacts (business, system, API, data, integration, dependencies), with backward-compatibility (Breaking/Non-breaking/Unknown), risk and traceability. Use this whenever the user asks "what changed?", "what's the difference between v1 and v2?", "what does this change break?", "impact analysis", "compare these two", reviews a revised spec/contract/PR, or a requirement or decision changes mid-project. Part of LaziqueStack (lazique-stack:wait-what-changed).
---

# wait-what-changed — Change Comparison & Impact Analysis

Answer two questions for every change: **What changed?** and **What does it affect?**

A diff tells you lines moved; people need to know consequences — which consumer breaks, which data needs migrating, which decision is now invalid, which work has to be redone. And just as important: what did **not** change, so nobody redoes work that's still valid.

## Scope

**In scope:** comparing baseline vs updated versions of any artifact; classifying changes; business, system, API, data, integration and dependency impact; backward compatibility; risk; change traceability (which requirement/decision drove the change, which deliverables/skills it touches).

**Out of scope:** making or reverting the change (owner skills / `get-it-done`), deciding whether the change is a good idea (that's the user's call, informed by this analysis), testing the changed thing (`qa-what-if`), investigating an unknown system from scratch (`lets-find-out`).

## Finding the two versions

Auto-detect, and only ask when it's genuinely ambiguous which side is the baseline:
- **Git repository:** use read-only git (`git diff`, `git log`, `git show <ref>:<path>`) between the refs/branches/commits the user mentions, or working tree vs `HEAD`, or a branch vs its merge base.
- **Two files or folders** (`v1/` vs `v2/`, `spec-old.md` vs `spec.md`): compare them directly.
- **Versions in the conversation** (a pasted earlier version, a previous decision): use those.
State exactly what you compared (paths, refs, dates) at the top of the report.

## Method

1. **Identify the artifact type(s)** and compare **semantically** by their natural units:
   - Requirements → by ID (FR/NFR/SEC…), wording and meaning.
   - API contracts → operations, parameters, request/response fields, types, required-ness, status codes, auth, error codes.
   - Schemas → tables, columns, types, nullability, keys, constraints, indexes.
   - Code → behavior and public interfaces, not formatting.
   - Processes/plans → steps, roles, order, approvals, milestones, dates, scope.
   - Documents → sections and claims.
   Collapse pure wording/formatting edits into one line ("12 wording-only edits, no meaning change").
2. **Classify** each change: **Added / Modified / Removed**, and summarize **Unchanged** areas at the level that matters.
3. **Assess impact** per change across the relevant dimensions — Business, System, API, Data, Integration, Dependencies — rating **H/M/L** with a short reason. Name the affected consumers, teams, deliverables or LaziqueStack skills (e.g. "design-the-data must add a migration", "check-the-business UAT scenarios TS-04..06 obsolete").
4. **Backward compatibility** per change: **Breaking** (existing consumers/data/processes fail or behave differently), **Non-breaking**, or **Unknown** (say what would decide it). Typical breaking: removed/renamed field or endpoint, newly required input, narrowed type/enum, changed meaning of an existing value, tighter constraint on existing data.
5. **Risks:** what could go wrong rolling this out (data migration, consumers not updated, partial deploy, rollback difficulty).
6. **Trace:** link changes to the reason (requirement ID, decision, ticket, commit message) when known, and list deliverables that are now out of date.

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English).

```
## What Changed: <artifact> (<baseline> → <updated>)

**Summary:** <2–3 lines: the nature of the change, count by type, whether anything is breaking>

### Changes
| ID | Type | Item | Before | After | Impact (area: H/M/L) | Compat | Affects |
|----|------|------|--------|-------|----------------------|--------|---------|
| C-01 | Modified | POST /refunds `amount` | number | integer (satang) | API: H, Data: M | Breaking | mobile app, design-the-data |

### Unchanged
- <areas confirmed unchanged that people might worry about>

### Breaking Changes & Required Actions
- C-01 → <what consumers/owners must do>

### Risks
- <risk> — Mitigation: <...>

### Traceability
- C-01 ← <requirement/decision/commit>
- Out-of-date deliverables: <list>

### Not Compared
- <anything skipped or unreadable>

### Suggested Next Step
- <e.g. owners update X; `qa-what-if` on changed areas>
```

Scale down for small changes: a three-row table and two lines of impact is fine. If the analysis is substantial, end with a one-line offer to save it as `change-impact-<topic>.md`. Don't write the file unless the user agrees or asked.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:wait-what-changed`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`, e.g. after a decision or requirement change): use handed-over versions and context. Return the report plus:

```
### Handoff
- Objective:
- Compared: <baseline → updated>
- Breaking changes: <IDs>
- Affected skills/deliverables: <skill → what must be redone>
- Still valid (no rework needed): <...>
- Assumptions (unverified):
- Open issues:
- Evidence: <commands/paths used>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Baseline missing:** say so and ask for it (or the ref/date); without a baseline you can describe the current state, not the change.
- **Huge diff:** group by area, analyze high-impact areas fully (public interfaces, data, money, security), summarize the rest with counts, and list what wasn't examined in detail.
- **Can't determine compatibility** without knowing consumers: mark Unknown and list which consumers to check.
