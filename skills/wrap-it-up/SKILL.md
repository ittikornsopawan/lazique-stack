---
name: wrap-it-up
description: Final delivery and handoff — check completeness, consistency and traceability of the deliverables, confirm they passed verification, and write a handoff document (summary, deliverables, decisions, assumptions, constraints, changes, outstanding issues, next steps) that lets the recipient continue without reading the whole conversation. Use this whenever the user wants to hand over, deliver, close out, package up, write the handover/handoff/delivery note, "wrap up", or finish a piece of work for a client, team, reviewer or another AI session. Part of LaziqueStack (lazique-stack:wrap-it-up). Requires a show-me-proof Pass for the deliverables.
---

# wrap-it-up — Final Delivery & Handoff

Close the work so the next person can pick it up cold: what was delivered, why it's this way, what's proven, what's still open, and exactly what to do next.

A handoff succeeds when the recipient never has to scroll back through the conversation or ask "wait, why did we…?". It fails quietly when it hides an open issue or calls unverified work "done" — so this skill delivers only verified work and states everything open plainly.

## Delivery gate — No Pass, No Delivery

Final delivery requires a **Pass** verdict from `show-me-proof` that covers the deliverables being handed over (look for `verification/<topic>-<date>/report.md`, or a verdict in the conversation, and check it covers *these* deliverables at *this* version).

- **Pass covers everything delivered →** proceed.
- **No verification, Fail, Cannot verify, or the Pass covers only part / an older version →** do not produce the delivery handoff. Explain briefly what's missing (which deliverables lack a Pass, or which criteria failed) and recommend `lazique-stack:show-me-proof` (after fixes by the owners if it failed). Offer to run the wrap-up as soon as it passes.
- Never describe unverified work as delivered, done or complete.

## Scope

**In scope:** completeness, consistency and traceability checks; summarizing deliverables, decisions, assumptions, constraints, changes and outstanding issues; preparing the handover; next steps.

**Out of scope:** verifying (`show-me-proof`), fixing gaps found (owner skills), committing/pushing/PRs (`git-it-done`), sending the handoff to anyone (the user decides; don't email/post it).

## Method

1. **Collect automatically.** From the conversation and the project: deliverable files, analyses, plans, designs, QA reports (`qa-what-if`), verification folder (`show-me-proof`), UAT/acceptance (`check-the-business`), change analyses (`wait-what-changed`), decision history. In a git repository, use read-only `git status` / `git log` / `git diff --stat` to list what changed. Ask the user only for what you can't find (e.g. who receives it, if it matters and isn't clear).
2. **Gate check** as above.
3. **Completeness:** every planned deliverable/requirement is delivered, explicitly deferred, or listed as outstanding. Nothing silently missing.
4. **Consistency:** deliverables agree with each other and with the latest decisions (same names, numbers, versions; no deliverable built on a superseded decision). Flag conflicts.
5. **Traceability:** requirements → deliverables → verification evidence; note any requirement without a deliverable or without evidence.
6. **Know the reader.** Infer the recipient from context (client, developer team, business owner, another AI session) and write layered: a summary anyone can read first, then details. For an AI recipient, favor exact paths, decisions with reasons, and next steps phrased as executable actions.
7. **Write the handoff file** and summarize in chat.

## Handoff document

Write `handoff-<topic>.md` in the project (follow conventions; otherwise the project root or `docs/`). Respond and write in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English) — unless the recipient clearly needs another language.

```
# Handoff: <topic>
Date: <date> · Version: <commit/tag/folder> · Verification: PASS (<verification/…/report.md>, tally)

## Summary
<5–8 lines: what was asked, what is delivered, state, the one thing the recipient must know>

## Deliverables
| Deliverable | Path | Purpose | Verified by |
|-------------|------|---------|-------------|

## Decisions
- <decision> — Why: <reason> — Date/Source

## Changes (if this updates earlier work)
- <what changed vs before; link change analysis>

## Assumptions & Constraints
- A: <assumption — still unconfirmed?>
- C: <constraint>

## Traceability
| Requirement | Deliverable | Evidence |
|-------------|-------------|----------|

## Outstanding Issues
| Issue | Severity | Owner | Due/Next action |
|-------|----------|-------|-----------------|

## Next Steps
1. <concrete action, who, where>

## How to Use / Run
<only if relevant: how to open, run, deploy, or where to start reading>
```

Drop sections that are truly empty, but keep Outstanding Issues (write "None known") and Next Steps.

## Chat summary

```
## Wrapped up: <topic>
- Handoff: `<path>`
- Verification: PASS (<tally>)
- Deliverables: <n> · Outstanding issues: <n> (<highest severity>)
- Next: <first next step>; if this is in git, `lazique-stack:git-it-done` can prepare the commit/PR
```

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:wrap-it-up`): apply the gate; don't invoke other skills automatically; recommend `show-me-proof` or `git-it-done` as needed.

**Orchestrated** (called by `lazique-stack:lazy-mode` as the delivery step): use handed-over deliverables, verification and decisions. Return the chat summary plus:

```
### Handoff
- Objective:
- Delivered: <paths>
- Verification: <verdict + path>
- Outstanding issues:
- Status: completed | blocked (verification missing/failed: <details>)
- Recommended next action: <git-it-done | none>
```

## Failure handling

- **Verification missing or failed:** stop at the gate (above). Don't write a delivery handoff.
- **Inconsistency found** (deliverables disagree, built on a superseded decision): list it under Outstanding Issues and tell the user — if it invalidates what was verified, the gate isn't met.
- **Too much material:** summarize at the top, link details by path rather than copying them in.
