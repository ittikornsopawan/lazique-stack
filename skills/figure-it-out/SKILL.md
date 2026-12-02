---
name: figure-it-out
description: Analyze a problem, business need or request and turn it into a clear problem statement, objectives, stakeholders, traceable requirements (FR/NFR IDs), constraints, assumptions and measurable success criteria — including root cause analysis when something is going wrong. Use this whenever the user brings a vague idea, a pain point, a feature request, a complaint, a brief or meeting notes and needs to know what actually needs solving before planning or building — even if they just say "help me think this through", "what do we really need?", "why does this keep happening?", "write requirements for X" or "analyze this request". Works for any domain, not only software. Part of LaziqueStack (lazique-stack:figure-it-out).
---

# figure-it-out

Answer at once from the context you have. Be compact: the template gives structure, not length.

Rules:
- Treat a proposed solution ("buy a tool", "build a system") as a candidate; analyze the need behind it.
- Every target, threshold, count or deadline the user didn't give — even "zero" — is marked (proposed) or (assumed). Never present it as fact. (A sample size for a check, like "the last 10 tickets", is fine.)
- In a deliverable, anything not yet known (purpose, dates, quantities, menus, equipment) is a `[CONFIRM: …]` placeholder, never an invented detail.
- Reply in the language of the user's latest message; technical terms in English.
- Every hard fact the user gave (budget, headcount, duration, dates, location, team size) goes under Constraints.
- Compact: every section ≤ 3 bullets, one line each (Constraints may list all the user's facts). Omit a section that would be empty. No intro, no closing summary.

Template:

```
## Analysis: <topic>
**Problem:** <1–2 sentences>
**Root cause** (only if something is going wrong; ONE line, steps joined by →): symptom → why → why → cause (assumed unless evidenced)
**Objectives:** OBJ-01 …
**Requirements:**
| ID | Requirement | Serves |
|----|-------------|--------|
| FR-01 | … | OBJ-01 |
| NFR-01 | … | OBJ-01 |
**Constraints:** C-01 …
**Assumptions:** A-01 …
**Success criteria:** SC-01 <observable> → OBJ-01
**Questions (≤3, each with my proposed answer):** Q-01 … — proposed: …
**Next:** <the cheapest concrete check that confirms or kills the root cause (e.g. "trace the last 10 chased tickets"); then lazique-stack:make-a-plan>
```

IDs are required; no priorities (make-a-plan does that). If the user asked for something to use (e.g. a vendor brief, an email), write it in full after the template, in plain language, ready to send — it is the main deliverable, so don't cut it short.

Standalone: don't call other skills; name the next one instead. Orchestrated (called by lazique-stack:lazy-mode): use the inputs handed over, don't re-ask, and end with:
`### Handoff` — Objective · Requirements (ID range) · Constraints · Assumptions · Open questions (Q-IDs) · Status (completed | partial | blocked) · Next action
