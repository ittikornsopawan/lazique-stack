Good call to pause before buying. "Tickets get lost at shift change" is a symptom, and a new tool only fixes it if the cause is the tool. Here is how I'd find out, and what I'd guess.

## What "lost" could mean (these have different fixes)

1. **Never picked up**: the ticket sits unassigned or in a shared queue and nobody owns it.
2. **Picked up, then dropped at handoff**: the day agent had it, left, and the night agent didn't know its state.
3. **Context lost**: the night agent picks it up but has to re-ask the customer, so the customer experiences it as lost.
4. **Lives outside the system**: the ticket is in someone's inbox, chat, or notebook, not the ticketing tool.
5. **Falls between statuses**: for example "waiting on customer" or "waiting on engineering" with no owner and no follow-up date.
6. **Timezone/coverage gap**: nobody is actually on shift for some hours, or the queue isn't monitored at the boundary.

## Likely causes (my hypotheses, not facts yet)

- No written handoff routine, so it depends on memory and goodwill.
- Tickets have no single named owner, and ownership doesn't transfer at shift end.
- Intake channels are scattered (email, chat, phone, social) and not all land in one queue.
- Nothing flags a ticket that has had no reply for X hours.
- Notes on tickets are thin, so a stranger can't continue them.

Most of these are process problems. A new tool helps with some (alerts, assignment rules), but a better tool with the same habits will lose tickets too.

## Quick investigation (about one week of effort)

1. **Pull the data from your current tool**: for the last 4-8 weeks, list tickets that got a customer chase-up. For each, record when it was created, when it changed hands, the last agent action, and the current status.
2. **Classify each into the six buckets above.** 20-30 tickets is enough to see a pattern. Is it mostly one bucket?
3. **Check timing**: do the losses cluster around the handoff hour? If not, shift change may not be the real cause.
4. **Sit with both shifts for an hour.** Watch how handoff happens in practice. Ask the night team what they receive and what they wish they had.
5. **Count channels**: where can a customer reach you, and does every one create a ticket?
6. **Check current tool features you aren't using**: assignment rules, SLA timers, views like "no reply in 4h", required fields, macros. Many teams already own the fix.

## Cheap fixes to trial before buying (2 weeks)

- A 5-minute handoff routine: each agent lists open tickets with status and next step, in a fixed place.
- Every open ticket has exactly one named owner, reassigned explicitly at shift end.
- A saved view or alert for tickets with no activity in N hours.
- A required "next step + who" note on any ticket that changes hands.
- One intake queue for all channels.

Then re-measure the chase-up rate (currently about twice a week). If it drops to near zero, you didn't need a new tool.

## What you'd really need if the tool is the problem

Only buy if the investigation shows a concrete gap, such as: can't unify channels, no SLA/idle alerts, no ownership/handoff features, or poor notes and history. Write those as 5-8 must-have requirements from real failures, then compare vendors (or your current tool's higher tier) against that list. Run a trial with the real handoff scenario.

## For the boss

"We lose about 2 tickets a week to chasing. Before spending, we'll spend a week finding the cause and two weeks testing no-cost fixes. If the problem remains and it traces to a specific tool gap, we'll buy against that requirement list."

## Questions I'd need answered
- What tool do you use now, and how many tickets per day?
- How many people per shift, and what hours does each cover?
- Which channels do customers use?
- Do you have the data to list the chased tickets?

Not checked: I haven't seen your tool, data, or team, so the causes above are hypotheses to test, not conclusions.
