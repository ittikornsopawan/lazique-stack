---
name: define-the-quality
description: Define quality attributes and non-functional requirements as measurable targets — performance, scalability, availability, reliability, maintainability, observability, capacity, resilience, usability, accessibility, compatibility, recovery and operational requirements (or accuracy, timeliness, consistency for non-software work) — each with a metric, target, measurement method and Confirmed/Proposed status. Use this whenever the user asks how fast, how reliable, how many users, what uptime/SLA/SLO, what "good enough" means, needs NFRs, or is about to build or buy something where quality expectations are unstated — even if they only say "it needs to be fast", "must handle the load", "what should our SLA be?" or "define non-functional requirements". Part of LaziqueStack (lazique-stack:define-the-quality).
---

# define-the-quality — Quality Attributes & Non-functional Requirements

Turn vague expectations ("fast", "reliable", "easy to use") into targets someone can measure and verify.

An unmeasurable quality requirement can't be designed for, tested or argued about productively. But an invented number presented as agreed is worse — it quietly becomes a contract nobody signed. So every target here carries its status: **Confirmed** (from the user or a source) or **Proposed** (your suggestion, needing confirmation).

## Scope

**In scope:** performance, scalability, availability, reliability, maintainability, observability, capacity, resilience, usability, accessibility, compatibility, recovery (RTO/RPO), operational requirements. For non-software work, the equivalent qualities: accuracy, timeliness, consistency, completeness, reliability, turnaround.

**Out of scope (recommend instead):**
- Security requirements and controls → `secure-the-design`.
- Functional requirements / the problem itself → `figure-it-out`.
- Designing how to achieve the targets → `get-it-done` / `design-the-api` / `design-the-data`.
- Testing against the targets → `qa-what-if` (challenge) and `show-me-proof` (evidence).

## Method

1. **Gather context.** Requirements (continue the existing NFR numbering if `figure-it-out` produced NFR IDs), users and usage (who, how many, when, where), business impact of slowness or downtime, existing SLAs/contracts, current measurements, constraints (budget, platform). Use what's available; ask only for facts that change targets materially (e.g. peak concurrent users, whether downtime costs money), once, with your proposed answer.
2. **Pick the relevant attributes.** Choose by risk and context — an internal tool for 20 people doesn't need a scalability section; a public checkout does. List the attributes you skipped in one line with the reason, so the omission is visible and deliberate.
3. **Make each one measurable.** For each: what metric, what target, under what conditions (load, data size, environment), and how it will be measured (tool, test, monitor, survey, sample audit). Prefer percentiles to averages for latency (p95/p99), and state the measurement window for availability (e.g. monthly).
4. **Set targets honestly.**
   - Number from the user, a contract, a standard or an existing measurement → **Confirmed**, with source.
   - No number available → propose a sensible value with a one-line rationale (usage, impact, common practice for this kind of system) → **Proposed**. Never present it as agreed.
5. **Check consistency and cost.** Flag targets that conflict (e.g. 99.99% availability on a single server, strict latency with heavy synchronous integrations) or that are expensive to achieve relative to the value, and say what each extra "nine" or tighter target would roughly require.
6. **Feed the next skills.** Note what `qa-what-if` should test and what evidence `show-me-proof` would need for each target.

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English). Keep it compact.

```
## Quality Requirements: <system/work>

**Context:** <users, usage pattern, criticality — 2–3 lines; mark assumed facts>

### Requirements
| ID | Attribute | Requirement | Metric | Target | How measured | Status |
|----|-----------|-------------|--------|--------|--------------|--------|
| NFR-01 | Performance | Search returns results quickly | p95 latency, 100 concurrent users | ≤ 800 ms | Load test (k6) + APM | Proposed — <rationale> |
| NFR-02 | Availability | ... | Monthly uptime | 99.5% | Uptime monitor | Confirmed — contract §4 |

### Not Covered
- <attributes skipped> — <why not relevant here>

### Conflicts & Cost Notes
- <conflicting or costly targets and what they imply>

### Verification Hints
- NFR-01 → `qa-what-if`: <scenario>; `show-me-proof`: <evidence needed>

### Assumptions
- <assumption>

### To Confirm
- <Proposed targets the user should confirm, highest impact first>

### Suggested Next Step
- <e.g. confirm Proposed targets, then `get-it-done` / `qa-what-if`>
```

If the requirements are substantial or will be used later, end with a one-line offer to save them as a markdown file (e.g. `quality-requirements-<topic>.md`), or to append them to an existing requirements/analysis document if one exists. Don't write the file unless the user agrees or asked.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:define-the-quality`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements and context; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions confirmed by user:
- Requirements: <NFR ID range; Confirmed vs Proposed counts>
- Constraints:
- Assumptions (unverified):
- Dependencies:
- Open issues: <targets awaiting confirmation>
- Evidence: <sources for Confirmed targets>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **No usage information at all:** state the usage you assumed (as Assumptions) and derive Proposed targets from it, so the user can correct one assumption instead of every number.
- **User insists on an unrealistic target:** record it as Confirmed (it's their call), and add a Conflicts & Cost note explaining what it will take.
- **Existing SLA conflicts with a new expectation:** report both with sources; don't silently choose.
