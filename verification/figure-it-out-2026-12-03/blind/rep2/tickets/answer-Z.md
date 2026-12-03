## Analysis: Tickets lost between day and night shifts

**Problem:** Tickets get lost at the day/night handover, and customers chase twice a week on average. Management wants to buy a better ticketing tool, but nobody has shown the current tool is the cause.

**Root cause:** customers chase → ticket stalls or is not picked up after shift change → no explicit handover of open tickets (owner/status not visible or not reviewed) → handover is informal or skips a step, so open tickets have no named owner at shift end (assumed, not evidenced)

**Objectives:**
- OBJ-01 No open ticket is left without a named owner across a shift change.
- OBJ-02 Customers do not need to chase for status.
- OBJ-03 Spend on a tool only if the process fix proves insufficient.

**Requirements:**
| ID | Requirement | Serves |
|----|-------------|--------|
| FR-01 | Every open ticket has one named owner and a status at all times | OBJ-01 |
| FR-02 | At shift end, the outgoing shift hands over open tickets (a list or view) and the incoming shift acknowledges it | OBJ-01 |
| FR-03 | Customers get an update or an expected-response time without having to ask | OBJ-02 |
| NFR-01 | Handover takes (proposed) ≤ 15 min per shift | OBJ-01 |
| NFR-02 | Any tool change is evaluated only against gaps found in the current tool | OBJ-03 |

**Constraints:**
- C-01 Customers chase about twice a week on average (user-stated).
- C-02 Two shifts, day and night (user-stated).
- C-03 Budget, team size and current tool: unknown.

**Assumptions:**
- A-01 The current tool can already show owner, status and queues by shift (assumed).
- A-02 Handover is verbal or by chat, with no checklist (assumed).
- A-03 "Lost" means unowned or unnoticed, not deleted (assumed).

**Success criteria:**
- SC-01 Chases fall from about 2 per week to (proposed) ≤ 1 per month → OBJ-02
- SC-02 (proposed) 100% of open tickets have an owner at each shift change, checked by a daily sample → OBJ-01

**Questions (≤3, each with my proposed answer):**
- Q-01 Which tool do you use now, and does it support owner, status, queue and filters? — proposed: yes, mostly; the gap is in how it is used.
- Q-02 How is handover done today? — proposed: informal chat or verbal, with no required acknowledgement.
- Q-03 Does the customer get any automatic acknowledgement or update? — proposed: no.

**Next:** Trace the last 10 chased tickets: where each stalled, whether it crossed a shift change, and whether the current tool held the owner and status. If most stalled at handover with no owner, trial a written handover checklist plus an "unowned/stale ticket" view for 2–4 weeks (proposed) before buying anything; then lazique-stack:make-a-plan.
