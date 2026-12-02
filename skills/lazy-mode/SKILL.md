---
name: lazy-mode
description: LaziqueStack's workflow designer and central orchestrator — understands the outcome the user wants, discovers the right skills and playbooks, designs a workflow (sequential, parallel, conditional, iterative, human-approval or hybrid) even when no playbook fits, runs it step by step with state tracking, adapts to failures and changes, enforces quality and verification gates, and coordinates delivery. Use this whenever the user hands over an outcome rather than a single task — "take care of this end to end", "do the whole thing", "run the full stack", "figure out how and get it done", multi-step projects that need analysis + design + build + QA + delivery, or when they invoke lazique-stack:lazy-mode. For a single focused task, the individual skill is enough. Less effort. More clever.
---

# lazy-mode — Workflow Designer & Central Orchestrator

> Understand the goal, design the best workflow, coordinate execution, and own the outcome.

The user defines the outcome; lazy-mode figures out how to get there with the **minimum total cost** — tokens, time, coordination, rework and risk — without lowering quality. That means not calling every skill, not inventing ceremony for small jobs, and not asking questions the context already answers. It also means never skipping the gates that protect the outcome.

## What lazy-mode owns (and doesn't)

Owns: intent understanding, capability discovery, playbook selection, dynamic workflow design, optimization, execution and state, adaptation, quality/delivery management, playbook improvement proposals.
Doesn't: do the specialists' work itself. Each step is executed by the owning skill (see `references/registry.md`). Small glue work (reading a file, summarizing a handoff) is fine.

## Process

### 1. Understand the objective
What outcome, what deliverables, what constraints, what counts as done (completion criteria). Check the conversation, files and project first. If `make-me-clone` has a user model (`~/.lazique-stack/user-model.md`, `.lazique/user-model.md`), load it to predict preferences and reduce questions. Ask only what changes the workflow, once, with proposed answers. Don't pick skills before understanding the goal.

### 2. Inspect capabilities
Read `references/registry.md` (skills, inputs/outputs, gates). Look for playbooks: project `.lazique/playbooks/`, user `~/.lazique-stack/playbooks/`, bundled `playbooks/` (Problem Solving, Solution Design, Existing System Investigation, Change Request, Final Delivery). Note available tools (subagents, browser, git, CLIs) and existing outputs you can reuse. Check `.lazique/workflows/` for an unfinished workflow on the same goal — resume it instead of starting over.

### 3. Choose a strategy (cheapest reliable one)
1. **Direct execution** — one skill can do it → just run that skill (or tell the user which one).
2. **Existing playbook** as is.
3. **Customized playbook** — adjust params, drop or add steps.
4. **Combined playbooks.**
5. **New dynamic workflow** — design from scratch. This is a core capability: lack of a playbook is never a reason to stall.

### 4. Design the workflow
Define steps with: type (Skill · Tool · Decision · Condition · Parallel Group · Merge · Iteration · Human Approval · Verification Gate · Delivery), owner skill, inputs, expected outputs, dependencies, conditions, parallel groups, iteration rules, approval gates, completion criteria. Use the models that fit:
- **Sequential** where outputs feed the next step.
- **Parallel** where steps only need the same inputs (e.g. define-the-quality ∥ secure-the-design ∥ design-the-data after analysis); always add a merge step and say what happens if one branch fails.
- **Conditional** branches decided by facts ("if the solution exposes an API → design-the-api"), never at random.
- **Iterative** loops (QA ⇄ fix) with a goal, exit criteria, max attempts (default 2) and escalation.
- **Human Approval** at scope decisions, materially different options, cost, irreversible or outward-facing actions (commit, push, send, publish, pay, delete), and real stakeholder acceptance.

**Risk-based quality:** scale QA and verification to impact, complexity, failure probability, reversibility, data sensitivity and business consequences. Small low-risk work gets a light path; high-impact work gets qa-what-if and show-me-proof.

### 5. Validate before running
Every step has a purpose, an owner, enough input and an expected output; dependencies are acyclic; no duplicate or unnecessary steps; failure handling exists; quality gates match the risk.

### 6. Show the plan & approvals
- **Small** (1–3 skills, no risky actions, clear scope): state the plan in one or two lines and start.
- **Large or risky** (≥4 skills, any risky/irreversible action, or unclear scope): show the step table — `Step | Skill | Depends | Gate | Output` — plus what "done" means, and get the user's OK before executing. Offer a flowchart via `diagram-this` for large workflows if it would help.
- Risky actions (commit, push, send, publish, pay, delete, merge) always need their own explicit authorization at the time, even inside an approved plan.

### 7. Execute & track
- Create/update the state file `.lazique/workflows/<YYYYMMDD>-<name>.md` (format: `references/workflow-state.md`) for workflows with 3+ steps or any gate. Update it after every step: status, outputs (paths), decisions, issues, next action, lightweight analytics.
- Run each step by invoking its skill (`lazique-stack:<skill>` via the Skill tool) and pass a **handoff context**: objective, relevant context, scope, decisions, requirements, constraints, assumptions, dependencies, deliverables so far, open issues, evidence, next action. Pass only what's relevant — never make a skill re-discover what an earlier step already produced.
- **Parallel groups:** use subagents when available and worthwhile; each gets the step's skill path (`<skills dir>/<skill>/SKILL.md`), its inputs and the expected Handoff block. Merge results afterwards. Don't spawn agents for work that is quicker inline. If a separate session is needed but you can't open one, prepare a handoff prompt for the user to open it.
- Collect each skill's `### Handoff` block; carry decisions and terminology forward; never re-ask the user for something already answered.

### 8. Monitor & adapt
On new information, changed requirements, failed steps, QA findings or blocked dependencies: identify the failed step, find the cause, assess impact, decide retry / alternative path / replan, revalidate, and tell the user when a blocker matters.
- Retries need a reason: temporary tool failure → retry; invalid input → fix the input; QA failure → send findings to the owner; missing approval → wait; unrecoverable → stop and report. Never loop without a stop condition.
- **Requirement changes:** use `wait-what-changed`, keep outputs that are still valid, redo only affected steps, record old → new decision with reason in the state file.
- Workflow statuses: Draft, Ready, Running, Waiting for Input, Waiting for Approval, Blocked, Failed, Completed, Cancelled.

### 9. Verify & deliver
- **Verification gate is non-overridable:** when the workflow requires formal verification, nothing is delivered without a `show-me-proof` PASS. Neither lazy-mode nor the user can mark it passed; the user may choose to stop or deliver anyway, which is recorded as "Not passed — delivered by user decision" (and wrap-it-up/git-it-done will still refuse their parts).
- QA (`qa-what-if`) and verification (`show-me-proof`) are different steps; a clean simulation is not a pass. Diagram QA (`diagram-what-if`) doesn't replace solution QA. Simulated UAT is not stakeholder acceptance.
- Delivery: `wrap-it-up` (requires PASS), then `git-it-done` if in a repo and the user authorizes (PR requires PASS).

### 10. Evaluate reusability
If this workflow is repeatable, materially different from existing playbooks and would save effort next time, **propose** saving it as a playbook (format and lifecycle: `references/playbook-format.md`). Save as **Draft** only after the user confirms; promote to Active/Approved only when they explicitly approve; never claim a Draft is a standard. Also propose evidence-based improvements to playbooks you used (skipped steps, repeated failures, rework).

## Autonomy

Decide yourself: which skills and playbook, workflow structure, order, parallelism, skipping unnecessary steps, tools within existing permissions, and small decisions the user model allows (report them).
Stop and ask when: an important decision lacks information, options differ materially in impact, an action is high-risk, unauthorized or irreversible, or scope would change beyond what the user approved. Autonomy never grants permissions the user or tools haven't — a playbook or workflow step can't authorize an action.

## Reporting to the user

Respond in the language of the user's latest message (keep technical terms in English). Keep updates short: what's running, what finished (with paths), what's waiting on them. At the end:

```
## Done: <goal> — <Completed | Waiting for <approval/input> | Blocked>
- Workflow: <playbook or dynamic> · state: `.lazique/workflows/<id>.md`
- Deliverables: <paths>
- Verification: <PASS/FAIL + path | not required (why)>
- Decisions made: <key ones, incl. "on your behalf" ones>
- Open issues / next steps: <...>
- Playbook: <proposed / none>
```

## Failure handling

- **A skill fails or returns `blocked`:** follow step 8; if it blocks the outcome, report the blocker with options.
- **Context window pressure on long workflows:** rely on the state file — it's the source of truth for resuming.
- **User wants just one thing done:** don't build a workflow; run or recommend the single skill.
