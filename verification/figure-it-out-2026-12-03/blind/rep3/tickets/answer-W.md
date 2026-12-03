## Analysis: Tickets lost between day and night shifts

**Problem:** Tickets drop out of view at shift change, so customers follow up about twice a week on average. The boss wants to buy a ticketing tool, but nobody has yet shown that the current tool, rather than the handover process, is the cause.

**Root cause:** customers chase twice a week → ticket not picked up after shift change → no one clearly owns or sees open tickets at handover → no defined handover step (assumed; not yet evidenced)

**Objectives:**
- OBJ-01 No ticket is left unowned across a shift change.
- OBJ-02 Customers do not need to chase for status on a ticket already in the queue.
- OBJ-03 Decide whether a new tool is needed, based on evidence.

**Requirements:**
| ID | Requirement | Serves |
|----|-------------|--------|
| FR-01 | Every open ticket has a named owner or an explicit "unassigned" state | OBJ-01 |
| FR-02 | Each shift gets a list of open and in-progress tickets at handover | OBJ-01 |
| FR-03 | Tickets idle past a set time raise an alert (threshold [CONFIRM: hours]) | OBJ-02 |
| NFR-01 | Handover takes no more than 10 minutes per shift (proposed) | OBJ-01 |
| NFR-02 | Works with the current channels (email, chat, phone) [CONFIRM: which ones] | OBJ-03 |

**Constraints:**
- C-01 Customers chase about twice a week on average (the user's figure).
- C-02 Two shifts, day and night (headcount per shift unknown).
- C-03 The boss is inclined to buy a tool; budget [CONFIRM].

**Assumptions:**
- A-01 The current tool can already show ticket status, owner and age, but these views are not used at handover (assumed).
- A-02 "Lost" means unassigned or unseen, not deleted (assumed).
- A-03 Each chase is about one customer contacting us about one ticket (assumed).

**Success criteria:**
- SC-01 Chase contacts fall from about 2 per week to 0 or 1 per week (proposed) → OBJ-02
- SC-02 100% of open tickets have an owner at each shift change, checked by sampling (proposed) → OBJ-01
- SC-03 A written verdict that the current tool does or does not meet FR-01 to FR-03 → OBJ-03

**Questions (≤3, each with my proposed answer):**
- Q-01 What tool and channels do you use today? — proposed: a shared inbox or basic helpdesk with no handover view.
- Q-02 Is there a written handover step today? — proposed: no, just verbal or chat notes.
- Q-03 Do lost tickets cluster at particular times, channels or customers? — proposed: yes, near shift change, on tickets that arrive late in a shift.

**Next:** Trace the last 10 chased tickets: when each arrived, who last touched it, and whether it crossed a shift change unowned. If most did, try a one-page handover checklist with a daily "open and unowned" filter for two weeks and re-measure chases. Buy a tool only if the current one cannot meet FR-01 to FR-03; then lazique-stack:make-a-plan.
