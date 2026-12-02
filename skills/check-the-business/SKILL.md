---
name: check-the-business
description: Business acceptance and UAT — define business acceptance criteria, write UAT scenarios for real users, plan test data, validate business rules and workflows, run a clearly-labelled simulated persona walkthrough, collect stakeholder feedback, and produce an acceptance report (Accepted / Accepted with conditions / Rejected / Pending). Use this whenever the user needs UAT, user acceptance testing, business sign-off, a test script for business users, wants to know "will the business accept this?", "does this actually solve their problem?", or is preparing a handover to stakeholders — even if they only say "prepare UAT" or "get sign-off from ops". Part of LaziqueStack (lazique-stack:check-the-business). Not technical QA (qa-what-if) or evidence verification (show-me-proof).
---

# check-the-business — Business Acceptance & UAT

Find out whether the deliverable does the job for the people who have to live with it — and keep a clean line between "we think they'll accept it" and "they accepted it".

Technical correctness isn't acceptance. A feature can pass every test and still fail the business: wrong workflow, missing case the users hit daily, wording nobody understands. Equally, **a simulated walkthrough is never stakeholder acceptance** — only real people can accept. This skill prepares and records that acceptance honestly.

## Four things that are not the same

| | What it is | Who owns it |
|---|---|---|
| Technical QA | finding defects | `qa-what-if` |
| Business acceptance | does it serve the business/users | this skill |
| Simulated acceptance | AI walks through as a persona | this skill — always labelled **Simulated** |
| Actual stakeholder acceptance | real users test and sign off | real stakeholders; recorded here |

## Scope

**In scope:** business acceptance criteria, UAT scenarios, user/persona validation, business-rule validation, workflow validation, test data planning, stakeholder feedback collection, acceptance report.

**Out of scope:** defect hunting (`qa-what-if`), formal evidence gate (`show-me-proof` — a recorded stakeholder sign-off can be evidence there), fixing (owner skills), final handover (`wrap-it-up`).

## Method

1. **Inputs.** Requirements and success criteria (`figure-it-out`), acceptance criteria (`get-it-done`), QA findings (`qa-what-if`) and the deliverable itself. Don't re-ask what exists; ask only for facts that change UAT (who the real users/approvers are, their environment, the deadline), once, with proposed answers.
2. **Business acceptance criteria (BAC-xx):** what the business must see to accept — expressed in business outcomes and rules, traced to requirements/objectives. Reuse existing criteria; derived ones are marked as proposed.
3. **Personas/roles:** the real roles who will test (e.g. sales rep, sales manager, finance). One scenario set per role where workflows differ.
4. **UAT scenarios (UAT-xx):** realistic end-to-end business tasks, not technical test cases — the daily job, the month-end job, the exception (refund, rejection, late approval), the rule boundaries. Each: role, preconditions, steps in user language, expected business result, the BAC/requirement it covers. Include open QA findings that affect users as explicit scenarios or known issues.
5. **Test data plan:** for each scenario, the data needed (accounts, records in specific states, amounts at rule boundaries). Create **synthetic** sample data files where it helps testers start quickly. Never use or copy real customer/personal data.
6. **Simulated walkthrough (optional, clearly labelled):** walk each scenario as the persona against the deliverable/prototype/spec and note likely friction, gaps and rule mismatches. Label every result **Simulated** — it predicts, it doesn't accept.
7. **Collect actual results** when the user brings them back (filled CSV, notes, emails, meeting outcome): record per scenario Actual / Result / Tester / Date / Comment, and stakeholder feedback themes.
8. **Acceptance report** with status:
   - **Accepted** — real stakeholders passed the required scenarios and signed off.
   - **Accepted with conditions** — real sign-off with listed conditions (fixes, follow-ups, dates).
   - **Rejected** — real stakeholders rejected; reasons listed.
   - **Pending** — no actual stakeholder results yet (including when only the simulation was done). Never report Accepted from simulation.

## Deliverables

Write files in the project (follow conventions; otherwise `uat/`):

1. **`uat-<topic>.md`** — BACs, personas, scenarios, test data plan, simulated walkthrough results (labelled), instructions for testers, sign-off section.
2. **`uat-<topic>.csv`** — one row per scenario for testers to fill in a spreadsheet:
   `ID,Role,Scenario,Preconditions,Steps,Expected result,Covers,Actual result,Result (Pass/Fail/Blocked),Tester,Date,Comments`
   (Use proper CSV quoting; steps separated by " → " within the cell.)
3. **`uat-<topic>-testdata.*`** — synthetic sample data (CSV/JSON) when useful.
4. **Acceptance report** — appended to `uat-<topic>.md` once real results exist (or a Pending status section before that).

## Chat report

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English). Write the UAT content for testers in the language the testers use (usually the user's).

```
## Business Acceptance: <deliverable> — Status: Pending | Accepted | Accepted with conditions | Rejected

### Files
- `uat/uat-<topic>.md` · `uat/uat-<topic>.csv` · `uat/uat-<topic>-testdata.csv`

### Coverage
- <n> business acceptance criteria, <n> scenarios across roles <...>

### Simulated Walkthrough (not acceptance)
- <predicted friction / gaps, by scenario>

### Actual Results
- <summary of real results, or "none yet — send the CSV to <roles>">

### Conditions / Open Issues
- ...

### Suggested Next Step
- <e.g. run UAT with <roles> and send back the filled CSV; fix X via owner; then `wrap-it-up`>
```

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

## Failure handling

- **No access to real stakeholders:** deliver the UAT pack and simulation, status **Pending**, and say exactly who needs to run it.
- **Stakeholders disagree** (one accepts, one rejects): record both, status can't be Accepted until resolved; list the decision needed and who owns it.
- **UAT reveals a requirement gap** (works as specified, but the business needs something else): record it as a business finding and route to `figure-it-out`, not as a defect.
