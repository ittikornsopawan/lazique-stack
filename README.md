# LaziqueStack

**Less effort. More clever.** A general-purpose AI skill framework for Claude Code: 20 skills you can use one at a time, or let `lazy-mode` orchestrate them end to end.

> Use any Skill independently. Use the Orchestrator when you need the whole Stack.

## Install

```bash
/plugin marketplace add https://github.com/ittikornsopawan/lazique-stack.git
/plugin install lazique-stack@lazique-stack
```

Invoke a skill directly: `lazique-stack:figure-it-out`, or ask for the whole flow: `lazique-stack:lazy-mode`.

## Skills

| Group    | Skill                | Does                                             |
| -------- | -------------------- | ------------------------------------------------ |
| Meta     | `make-me-clone`      | learns how you think (user-confirmed user model) |
| Meta     | `lazy-mode`          | designs and runs workflows, playbooks, gates     |
| Core     | `lets-find-out`      | read-only investigation of existing systems      |
| Core     | `figure-it-out`      | problem, requirements, root cause                |
| Core     | `make-a-plan`        | scope, priorities, phases, risks                 |
| Core     | `get-it-done`        | builds the deliverable                           |
| Core     | `screen-play`        | single-file clickable prototype                  |
| Core     | `diagram-this`       | 12 diagram types → .drawio + .svg                |
| Core     | `diagram-what-if`    | diagram QA                                       |
| Core     | `qa-what-if`         | challenge/test, G/W/T scenarios                  |
| Core     | `wait-what-changed`  | change comparison & impact                       |
| Core     | `show-me-proof`      | evidence gate, 4 jurors + judge                  |
| Core     | `wrap-it-up`         | handoff (requires PASS)                          |
| Core     | `design-the-api`     | OpenAPI 3.1 + design notes                       |
| Core     | `design-the-data`    | data model, dictionary, migrations               |
| Core     | `define-the-quality` | measurable NFRs                                  |
| Core     | `secure-the-design`  | STRIDE threat model, SEC requirements            |
| Core     | `check-the-business` | UAT pack & acceptance                            |
| Optional | `git-it-done`        | branch, commit, PR (requires PASS)               |
| Optional | `break-it-down`      | backlog md + CSV for PM tools                    |

Design source: [handoff.md](handoff.md). Each skill has test cases in `skills/<skill>/evals/` (run with `claude plugin eval skills/<skill>`).
