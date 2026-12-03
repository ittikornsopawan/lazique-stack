## Analysis: Tickets lost between day and night shifts

**Problem:** Tickets drop out of sight at shift change, so customers chase twice a week on average. Management wants to buy "a better ticketing tool" before anyone knows whether the tool is the cause.
**Root cause:** Customers chase twice a week → ticket not picked up or answered after shift change → no explicit handover of open tickets → handover relies on memory/chat/notes, not a shared queue view (assumed, not evidenced) → cause: no defined handover step, or the current tool cannot show "open, owned, waiting" state clearly (assumed)
**Objectives:**
- OBJ-01 No ticket is silently dropped at shift change.
- OBJ-02 Cut customer chasers (proposed: by half).
- OBJ-03 Decide on a tool only if the evidence says the current one is the cause.

**Requirements:**
| ID | Requirement | Serves |
|----|-------------|--------|
| FR-01 | Every open ticket has a named owner at all times, including across shifts | OBJ-01 |
| FR-02 | Outgoing shift hands over open/waiting tickets in one agreed place and format | OBJ-01 |
| FR-03 | Incoming shift can filter to "open, not updated in X hours" (X proposed: 4) | OBJ-01, OBJ-02 |
| NFR-01 | Handover takes (proposed) under 10 minutes per shift | OBJ-01 |
| NFR-02 | Any fix works with current headcount and tools until the evidence justifies a purchase | OBJ-03 |

**Constraints:**
- C-01 Customers chase about twice a week on average (user-given).
- C-02 Two shifts (day and night); the boss wants a purchase decision.

**Assumptions:**
- A-01 Lost tickets are mostly ones left open or waiting at shift end, not new arrivals overnight (assumed).
- A-02 The current tool can already filter by status, owner and last update (assumed).
- A-03 Handover is currently verbal or by chat message, with no fixed format (assumed).

**Success criteria:**
- SC-01 Chasers fall from about 2 per week to (proposed) 1 or fewer per week, sustained for 4 weeks → OBJ-02
- SC-02 In a weekly spot check, 0 open tickets lack an owner or an update within the agreed window (proposed) → OBJ-01

**Questions (≤3, each with my proposed answer):**
- Q-01 What tool and handover method do you use today? — proposed: a ticket tool plus a chat message or verbal handover.
- Q-02 Are lost tickets mostly in-progress ones at shift end, or new ones arriving overnight? — proposed: in-progress ones at shift end.
- Q-03 Who decides the purchase, and by when? — proposed: the boss, with no fixed deadline.

**Next:** Trace the last 10 chased tickets from creation to chase: where did each stall, and was it at the handover? If most stall there with no owner or note, fix the handover first (an owner field plus a standard handover list). If the tool cannot show the needed state, write a short requirement list from FR-01 to FR-03 and take it to vendors; then lazique-stack:make-a-plan.
