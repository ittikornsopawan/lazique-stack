---
name: lets-find-out
description: Investigate and reverse-engineer what already exists — source code, APIs, databases, logs, workflows, existing processes, projects and documents — and report evidence-backed findings that separate verified facts from assumptions and unknowns. Use this whenever the user wants to understand how something currently works, trace where a behavior or rule comes from, find hidden business logic, map dependencies or side effects, assess technical debt, dig through logs, or audit an existing work product before changing it — even if they just say "how does X work?", "why does it do Y?", "where is Z handled?" or "check what's there". Part of LaziqueStack (lazique-stack:lets-find-out). Internal sources only; not for web or vendor research.
---

# lets-find-out — Investigation & Reverse Engineering

Find out what is really there, prove it, and hand it over so nobody has to dig again.

The value of this skill is trust: the next person (or skill) will build on these findings. A confident claim that turns out wrong costs far more than an honest "unknown", so every finding is labelled by how well it is proven.

## Scope

**In scope** — anything that already exists inside the user's environment:
source code, APIs (contracts and live read-only calls), databases (schema and read-only queries), logs, configs, workflows and pipelines, existing business processes, past projects, documents and work products.

**Out of scope:**
- External research (web search, vendor or library docs online). If a question can only be answered from outside, list it under Unknowns and say what source would settle it.
- Defining requirements or the problem → that is `figure-it-out`.
- Comparing two versions → that is `wait-what-changed`.
- Fixing anything. Report; don't repair.

## Safety: read-only

Investigation must never change the thing being investigated — a side effect would corrupt the evidence and could hurt a live system.

- Do freely: read files, search, `git log`/`blame`/`diff`, list and inspect, GET/HEAD requests, `SELECT`/`EXPLAIN`, read logs, run commands that only report (`--version`, `--help`, `--dry-run`, status commands).
- Ask first, explaining why it is needed: anything that writes, deletes, migrates, sends, POST/PUT/PATCH/DELETE, restarts, installs, or calls a production system in a way that could have side effects.
- Never print secrets you come across (tokens, passwords, keys). Note that they exist and where, masked.

## Method

1. **Frame the question.** Restate what needs to be found out and what "answered" looks like. Check the conversation and available files before asking the user anything; ask only if the target is genuinely ambiguous (e.g. which of three services).
2. **Map before diving.** Get the shape first: entry points, directory layout, config, schema list, main callers. This prevents deep-diving the wrong place.
3. **Trace the actual path.** Follow the real flow (call chain, data flow, process step) from trigger to outcome. Read the code that runs, not just names that sound right.
4. **Hunt the hidden parts.** Look specifically for: business rules buried in code/SQL/config, implicit dependencies, side effects (writes, events, emails, caches), feature flags, dead or duplicated logic, error paths, and technical debt.
5. **Prove or downgrade.** For each claim, cite evidence. If you cannot point to evidence, it is an assumption — label it so.
6. **Stop when the question is answered**, not when everything is explored. Note what you deliberately did not look at.

**Large investigations:** if the work splits into truly independent areas (e.g. three unrelated services), you may use parallel subagents, one per area, each returning findings in the format below. Don't spawn them for a single-area question — the coordination costs more than it saves.

## Evidence rules

- **Verified Fact** = has at least one concrete source: `path/file.ext:line`, a command and its relevant output, a query and its result, a log line with timestamp, or a document section.
- **Assumption** = plausible but not directly proven (inferred from naming, convention, partial evidence). Say what it is based on.
- **Unknown** = could not be determined from available sources. Say what would resolve it.
- Never upgrade an assumption to a fact because it "must be true". Reasoned inference is labelled as inference.

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English). Use this structure; drop empty sections, keep it as short as the findings allow.

```
## Findings: <question investigated>

**Answer:** <2–4 sentence direct answer to the question>

### Verified Facts
1. <fact> — Evidence: <source>

### Assumptions
1. <assumption> — Based on: <why it seems true>

### Unknowns
1. <what is unknown> — To resolve: <source/person/access needed>

### Risks
- <risk, hidden dependency, side effect or debt found> — Impact: <what could break/cost>

### Evidence Sources
- <files, commands, queries, logs, docs consulted>

### Not Investigated
- <areas deliberately skipped and why>

### Suggested Next Step
- <e.g. `lazique-stack:figure-it-out` to turn these findings into requirements>
```

If the findings are substantial (roughly more than one screen) or the user will need them later, end the report with a one-line offer to save them as a markdown file (e.g. `findings-<topic>.md`) — saved findings let a later session or skill pick up without re-investigating. Don't write the file unless they agree or asked for it.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:lets-find-out` directly): work only within this skill's scope. Do not invoke other skills automatically; recommend the next one instead (usually `figure-it-out`, or `wait-what-changed` when the user is about to change something). Do not widen the scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode` as a workflow step): use the context and inputs handed over — don't re-ask what is already known. Return the report plus a handoff block so the next step can continue without re-investigating:

```
### Handoff
- Objective: <what this step was asked to find>
- Scope covered / not covered:
- Key decisions or conclusions:
- Constraints discovered:
- Assumptions (unverified):
- Dependencies found:
- Open issues / unknowns:
- Evidence: <pointer to sources above>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **No access** (missing permission, credentials, offline system): stop that branch, record it as an Unknown with what access is needed, continue with the rest.
- **Conflicting evidence** (doc says A, code does B): report both with sources; code/data that actually runs outranks documentation, but flag the conflict as a Risk.
- **Too big to finish**: deliver what is proven so far with status `partial`, and list remaining areas.
