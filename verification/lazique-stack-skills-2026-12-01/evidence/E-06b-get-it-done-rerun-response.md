## Done: Support agent onboarding process (5-day ramp-up, Zendesk + Slack, buddy system)

**What I built:** A practical one-file process: roles, a pre-Day-1 checklist, a Day 1-5 plan (orientation, shadow, reply with review, solo with spot checks, independent plus sign-off), a Day 5 sign-off checklist, a one-page buddy guide, and short Zendesk and Slack quick references. Review is tied to the buddy: nothing goes to a customer unchecked until Day 4.

### Files
- `/private/tmp/claude-501/-Users-ittikorn-Workspaces-lazique-stack/1b61f484-fa44-463f-a146-8a23a8fafdb9/scratchpad/get-it-done-workspace/iteration-2/onboarding-process-doc/with_skill/outputs/support-agent-onboarding.md` — the process doc (new)

### Traceability
| Request point | Where satisfied | Status |
|---|---|---|
| Onboarding process for new support agents | Whole doc; Before Day 1 and Schedule | Covered |
| Zendesk and Slack | Day 1-5 tasks, quick-reference sections, access setup | Covered |
| 5-day ramp-up | Schedule, Day 1 to Day 5 | Covered |
| Buddy per new hire | Roles, buddy guide, buddy tasks per day | Covered |
| Practical | Checklists, daily check-ins, bracketed placeholders | Covered |

### Acceptance Criteria
- AC-01 Each of the 5 days has concrete, checkable tasks for the new hire. Traces: 5-day ramp-up
- AC-02 The buddy's duties are listed per day and in a guide. Traces: buddy
- AC-03 Zendesk and Slack setup, usage and etiquette are covered. Traces: Zendesk and Slack
- AC-04 Day 5 ends with a sign-off checklist someone can mark Yes/No. Traces: practical

### Decisions Made
- Build straight away, no check-in — the request was small and clear.
- Shadow, then reply with review, then solo with spot checks — new hires get live practice without risking customer quality.
- Sign-off is a checklist, not a pass/fail gate — a "No" becomes a Week 2 action.

### Assumptions
- Tier 1 / general support, with the agent role in Zendesk rather than admin.
- Channel names, view names, tags and the sample sizes (10 tickets, 5 spot checks, 3 months buddy tenure) are suggestions in `[brackets]`; none were agreed with you.
- No SLA numbers were invented. The Support Lead fills them in.

### Dependencies / Specialist Follow-ups
- Your actual macros, views, tags and policy links need to replace the placeholders. I had no access to your Zendesk or Slack.

### Verification Status
- Not tested. I re-read the doc against the request, but it has not been run with a real new hire.

### Suggested Next Step
- Fill in the bracketed items, then try it on the next hire. Run `lazique-stack:qa-what-if` if you want it challenged first.

Skipped: role-specific tracks (phone, chat, tiers) and any Zendesk or Slack admin setup steps. Risk: the bracketed numbers are guesses until you confirm them.
