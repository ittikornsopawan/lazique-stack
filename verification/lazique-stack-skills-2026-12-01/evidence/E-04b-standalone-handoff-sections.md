# E-04b Full text of each skill's 'Standalone vs orchestrated' section (handoff §19.2/19.3) — extracted verbatim

## break-it-down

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

---

## check-the-business

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:check-the-business`): stay in scope, don't invoke other skills automatically, recommend next ones.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements, deliverables and QA findings. Note that actual acceptance usually needs the workflow to pause for real people (a Human Approval step). Return the chat report plus:

```
### Handoff
- Objective:
- Status: Pending | Accepted | Accepted with conditions | Rejected  (actual vs simulated stated)
- Scenarios: <UAT ID range>; results: <pass/fail/blocked counts or none>
- Conditions / open issues:
- Deliverables: <file paths>
- Assumptions (unverified):
- Status: completed | waiting for stakeholders | blocked (<reason>)
- Recommended next action:
```

---

## define-the-quality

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

---

## design-the-api

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:design-the-api`): stay in scope, don't invoke other skills automatically, recommend the next one, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements and data model; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions:
- Deliverables: <file paths>
- Requirements coverage:
- Constraints:
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <inputs used; spec not yet validated by qa-what-if>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

---

## design-the-data

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:design-the-data`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements and API design; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions:
- Deliverables: <file paths>
- Requirements coverage:
- Constraints:
- Assumptions (unverified):
- Dependencies: <API mapping, diagram-this, secure-the-design for PII>
- Open issues:
- Evidence: <inputs used; migration not executed>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

---

## diagram-this

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:diagram-this`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use the handed-over source (data model, API, requirements); don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions: <type, preset, level of detail>
- Deliverables: <file paths>
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <renderer inspect output>
- Status: completed | partial | blocked (<reason>)
- Recommended next action: diagram-what-if
```

---

## diagram-what-if

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:diagram-what-if`): review only; don't edit the diagram and don't invoke other skills automatically; recommend `diagram-this` for fixes.

**Orchestrated** (called by `lazique-stack:lazy-mode`, typically `diagram-this → diagram-what-if → fix → recheck`): use the handed-over diagram and source. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Verdict:
- Findings: <IDs by severity>
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <checks run, sources compared>
- Status: completed | partial | blocked (<reason>)
- Recommended next action: <diagram-this fix D-xx | none>
```

---

## figure-it-out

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

---

## get-it-done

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

---

## git-it-done

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:git-it-done`): apply the rules; don't invoke other skills automatically; recommend `show-me-proof` if the gate isn't met.

**Orchestrated** (called by `lazique-stack:lazy-mode`, usually after `wrap-it-up`): the workflow's approval gate must have authorized commit/push/PR — Human Approval steps in a workflow count only if the user actually approved. Return the chat report plus:

```
### Handoff
- Objective:
- Branch / commits / PR:
- Verification: <verdict + path>
- Left untouched: <unrelated files>
- Status: completed | waiting for authorization | blocked (<reason>)
- Recommended next action: reviewer merges
```

---

## lazy-mode (orchestrator — execution/handoff section shown; see KF-5)

### 7. Execute & track
- Create/update the state file `.lazique/workflows/<YYYYMMDD>-<name>.md` (format: `references/workflow-state.md`) for workflows with 3+ steps or any gate. Update it after every step: status, outputs (paths), decisions, issues, next action, lightweight analytics.
- Run each step by invoking its skill (`lazique-stack:<skill>` via the Skill tool) and pass a **handoff context**: objective, relevant context, scope, decisions, requirements, constraints, assumptions, dependencies, deliverables so far, open issues, evidence, next action. Pass only what's relevant — never make a skill re-discover what an earlier step already produced.
- **Parallel groups:** use subagents when available and worthwhile; each gets the step's skill path (`<skills dir>/<skill>/SKILL.md`), its inputs and the expected Handoff block. Merge results afterwards. Don't spawn agents for work that is quicker inline. If a separate session is needed but you can't open one, prepare a handoff prompt for the user to open it.
- Collect each skill's `### Handoff` block; carry decisions and terminology forward; never re-ask the user for something already answered.

---

## lets-find-out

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

---

## make-a-plan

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

---

## make-me-clone

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:make-me-clone`): learn/apply/review as asked; don't invoke other skills.

**Orchestrated** (`lazique-stack:lazy-mode` consults it): return a compact profile for the task — relevant Facts and High-confidence Inferences, predicted choices for open decisions, and which decisions qualify as small-decision authority. It informs `lazy-mode`; it never replaces the user's approval gates.

```
### Handoff
- Relevant preferences / quality bar:
- Predicted choices: <decision → prediction (entry IDs, confidence)>
- Small decisions allowed: <list>
- Must ask user: <list>
```

---

## qa-what-if

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:qa-what-if`): review only; don't fix and don't invoke other skills automatically; recommend owners and next steps.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over artifacts and criteria; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Readiness:
- Findings by owner: <owner → QA IDs>
- Test scenarios: <TS ID range>
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <what was executed / inspected>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

---

## screen-play

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:screen-play`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements and solution context; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered: <screens/states included and excluded>
- Decisions: <fidelity, flows chosen>
- Deliverables: <file paths>
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <check.py output, __selftest result>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

---

## secure-the-design

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:secure-the-design`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements, API and data designs; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions:
- Requirements: <SEC ID range>
- Top risks: <T-IDs rated H>
- Constraints:
- Assumptions (unverified):
- Dependencies: <controls each owner skill must implement>
- Open issues:
- Evidence: <inputs reviewed>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

---

## show-me-proof

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:show-me-proof`): verify only; don't fix or invoke other skills automatically; recommend next steps. Standalone skills don't call this gate automatically — the user decides when to verify.

**Orchestrated** (called by `lazique-stack:lazy-mode` as a required gate): use the handed-over deliverables and criteria; the gate result is binding as above. Return the chat summary plus:

```
### Handoff
- Objective:
- Verdict: PASS | FAIL | CANNOT VERIFY (tally, jury type)
- Criteria met / not met / no evidence: <IDs>
- Evidence: verification/<topic>-<date>/
- Required fixes: <owner → items>
- Status: completed | blocked (<reason>)
- Recommended next action:
```

---

## wait-what-changed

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

---

## wrap-it-up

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

---

