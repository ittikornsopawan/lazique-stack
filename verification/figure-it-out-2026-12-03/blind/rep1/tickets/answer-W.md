Don't buy anything yet. "Tickets get lost at shift change" is a symptom, and a new tool only fixes it if the tool is the cause. Usually it isn't. Here is how I'd find out in about a week, using data you already have.

## Hypotheses (most to least likely)

1. **No explicit handover.** The day shift leaves tickets half-worked and the night shift doesn't know. The state lives in people's heads, DMs or personal notes, not in the ticket.
2. **Ownership is unclear.** Tickets are assigned to a person who has gone home, so nobody sees them in a shared queue.
3. **Status and next-step fields are not used.** "Open" covers everything: waiting on customer, waiting on engineering, in progress. Nobody can triage by looking.
4. **Tickets arrive through channels that bypass the system** (email inboxes, chat, phone, social) and are never logged.
5. **No follow-up or SLA trigger.** Nothing resurfaces a ticket that has sat for 24 hours.
6. **The tool really is the problem** (poor search, no assignment rules, no notifications). This is possible, but it is the last hypothesis to confirm, not the first.

## Find out what is happening (this week)

1. **Pull the numbers.** Take the last 4 to 8 weeks of tickets. For every customer chase ("any update?"), trace the original ticket and record:
   - Where it entered (email, chat, phone, form)
   - Who owned it, and which shift
   - When it was last touched, and by whom
   - Whether it crossed a shift boundary while open
   - Why it stalled: no owner, wrong status, waiting on someone else, or never logged
2. **Count and categorize.** Out of roughly 8 chases a month, how many are actually shift-handover losses? "Twice a week" may include other causes, such as slow engineering replies or tickets that were never created. Rank the causes by count.
3. **Watch a handover.** Sit in on 3 or 4 shift changes, day to night and night to day. Note what is said, written down or skipped, and what the incoming person looks at first.
4. **Ask each shift 3 questions.** "What do you do when you start?", "How do you know what the other shift left for you?" and "Tell me about the last ticket you lost." Don't ask what tool they want. Ask what happened.
5. **Check the tool's current setup.** Are views, filters, assignment rules, statuses, notifications and automations configured? Are they used? Most "bad tool" complaints turn out to be tools used at 20 percent of their capability.

## What you'll probably find, and the matching fix

| Finding | Cheapest fix | Needs a new tool? |
|---|---|---|
| No handover | A 10-minute written handover template (open, waiting, urgent, promised-to-customer), with a shared "needs handover" view | No |
| Tickets owned by individuals | Team queue, plus unassigned-at-end-of-shift rule | Usually no, just config |
| Vague statuses | 4 or 5 clear statuses plus a mandatory "next action and owner" note | No |
| Side channels | Route every channel into one inbox, with a rule that nothing counts unless it's a ticket | Maybe an integration |
| Nothing resurfaces stale tickets | A "no update in 24h" view or automation | Possibly a config change |
| Tool lacks the capabilities above | Evaluate replacement | Yes |

## What to tell the boss

- "We have a hypothesis list and a one-week test. If the data says the tool is the cause, we'll buy with a clear requirements list. If not, we fix process and config for roughly zero cost."
- If you do end up buying, a new tool with the same unclear ownership and no handover routine will lose tickets just as the old one did. Process comes first, tool second.
- The decision criteria should be requirements from the evidence: shared queues across shifts, mandatory owner and status, stale-ticket alerts, all channels in one place, handover notes visible on the ticket. Compare tools against those, not against a feature list.

## Success measure

Set a baseline now (customer chases per week, tickets untouched for over 24h, tickets that crossed a shift while open). Re-measure 4 weeks after any change. That tells you whether the fix worked, whether it is process or tool.

## What I need from you to go deeper

- Which tool you use now and how long you've had it
- How tickets come in (channels) and rough volume per shift
- Whether the data export is easy (I can help analyze a CSV)
- How handover happens today, even if "it doesn't"

I didn't have any of your data, so the hypotheses above are ranked by how common they are, not by evidence about your team. Verify them before acting on any.
