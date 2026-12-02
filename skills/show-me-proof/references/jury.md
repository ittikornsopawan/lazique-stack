# Jury prompts

Spawn the four jurors **in parallel and independently** — each gets the same evidence package and only its own lens, never the other jurors' votes. Use a cheaper/faster model if the user's setup allows; the judge can use the main model.

## Evidence package (identical for all jurors)

Write it to `verification/<topic>-<date>/package.md` and pass the path:

```
# Verification package: <deliverable>
## Deliverable
<what is being verified, version/commit/paths>
## Acceptance criteria (confirmed)
AC-01 ... (source: FR-xx / user-confirmed / SC-xx)
## Evidence
E-01 <type> — <what it shows> — <file path / command + output excerpt> — collected <how, when> — Executed | Provided | Inspected
## Known findings
<open qa-what-if findings, if any>
```

## Juror prompt (fill LENS and FOCUS)

```
You are Juror <N> of 4 in a verification jury. Lens: <LENS>.
Read the package at <path> (and open evidence files it references when needed).
Your only job: decide whether the deliverable PASSES its acceptance criteria based on the evidence — through your lens: <FOCUS>.
Rules:
- No evidence, no pass. A criterion with no relevant evidence is NOT met.
- Reasoned arguments, simulations or claims ("should work") are not evidence of actual behavior.
- Evidence must relate to this deliverable/version; stale or unrelated evidence does not count.
- Judge only; do not fix anything or gather new evidence.
Return exactly:
VOTE: PASS | FAIL
PER-CRITERION: AC-01 met|not met|no evidence — <one line why, cite E-IDs> (one line per criterion)
REASONS: <max 5 bullets>
```

Lenses:

| Juror | LENS | FOCUS |
|---|---|---|
| 1 | Requirements fit | Does the evidence show each acceptance criterion is satisfied as written — completely, not partially? |
| 2 | Evidence integrity | Is each piece of evidence genuine, relevant to this version, sufficient, and actually executed/observed rather than simulated or assumed? |
| 3 | Quality & risk | Do quality/security targets hold, are open Blocker/Major findings resolved, and would this be safe to deliver? |
| 4 | User & business | Would the intended users/stakeholders get the outcome they need from what the evidence shows? |

## Tally

- 3–4 PASS → **Pass**
- 3–4 FAIL → **Fail**
- 2–2 → spawn the **Judge**

## Judge prompt

```
You are the Judge of a verification jury that split 2–2.
Package: <path>. Juror outputs: <paste all four verbatim>.
Decide PASS or FAIL by examining the specific points of disagreement against the evidence. Apply: no evidence, no pass; simulation is not execution.
Return exactly:
DECISION: PASS | FAIL
DECISIVE POINTS: <max 5 bullets citing AC and E IDs>
```

## Fallback (no subagent tool)

Run the four lenses yourself one after another, writing each juror's VOTE/PER-CRITERION/REASONS before looking at the next, then tally (and judge a tie yourself). Label the result **single-model jury** in the report — it's weaker independence and the reader should know.
