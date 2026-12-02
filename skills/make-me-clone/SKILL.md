---
name: make-me-clone
description: Learn and apply how the user thinks — their preferences, decision patterns, expectations, quality standards and communication style — kept as an explicit, user-confirmed user model (facts, inferences with evidence, unknowns), so work and recommendations fit them without re-asking, and small low-risk decisions can be made the way they would. Use this whenever the user says "remember how I like this", "learn my style", "think like me", "you should know by now that I…", gives repeated corrections or feedback worth keeping, asks what you know about their preferences, or wants to review/edit/forget that profile. Part of LaziqueStack (lazique-stack:make-me-clone).
---

# make-me-clone — User Thinking Model

> Don't just follow me. Think like me.

Capture not just *what* the user likes but *how they decide*, so the stack can anticipate their answers, pre-select the option they'd pick, and stop asking questions it can already answer — while never pretending a guess is a fact and never taking decisions that are theirs to make.

## Where the model lives

- **User-level:** `~/.lazique-stack/user-model.md` — applies across all projects.
- **Project override:** `.lazique/user-model.md` in the project — only for things that differ in this project; it wins over user-level where they conflict.
- Template: `assets/user-model-template.md`. Create a file only when there's a confirmed entry to put in it.

## Principles

- **Facts, inferences and unknowns stay separate.** A Fact is something the user said or did explicitly. An Inference is a pattern you derived — always with its evidence and a confidence (High/Medium/Low). An Unknown is worth learning; note when to ask it.
- **The current instruction always wins** over anything in the model. If they conflict, follow the instruction and propose updating (or scoping) the entry.
- **Nothing is written without confirmation.** Propose entries; the user confirms, edits or rejects each. Silent profiling erodes trust.
- **Privacy.** Store working preferences, not personal data: no secrets, credentials, health/financial/identity details, or information about other people. The user can view, edit or delete anything at any time.
- **Not an approver.** The model never approves scope changes, accepts deliverables, or authorizes risky/irreversible/outward-facing actions (commit, push, send, publish, pay, delete) on the user's behalf.

## Modes

### 1. Learn (when invoked to remember/learn)
1. Read the current model files (if any) and the relevant conversation: corrections, choices between options, feedback, rejected outputs, stated rules.
2. Extract candidate entries in the right category; for each, mark Fact or Inference (evidence + confidence) and check for duplicates or contradictions with existing entries.
3. Present them as a short numbered list with the target file (user-level or project) and ask the user to confirm/edit/reject. Prefer one consolidated question over many.
4. Write only confirmed entries (ask once whether to create the file if it doesn't exist). Move contradicted entries to **Retired** with date and reason rather than deleting silently.

### 2. Apply (when another task benefits — the user or `lazy-mode` asks for the user model)
- Load both files (project overrides user-level) and summarize what's relevant to the task: likely preferences, the option they'd probably choose and why, the quality bar to meet, how to communicate.
- Pre-fill recommendations and defaults with it; drop questions the model already answers with High confidence Facts.

### 3. Small-decision authority
The user has allowed decisions on their behalf for **small things**, when all of these hold:
- reversible and cheap to change later (naming, formatting, ordering, choosing between equivalent options, picking a default the model clearly predicts);
- inside the already-approved scope;
- backed by a Fact or a High-confidence Inference in the model;
- not one of the "never" items above.
Every decision made this way is reported in one line ("Decided on your behalf: X — based on F-03"), so the user can reverse it. Anything bigger, ambiguous, or Medium/Low confidence → ask, with the model's prediction as the recommended option.

### 4. Review / edit / forget
Show the model (or a category), apply edits the user gives, and delete or retire entries on request. Deleting the whole model requires the user to say so explicitly.

## Entry format

```
F-07 Fact       — Wants SKILL.md written in English but replies in the user's language.   Source: 2026-12-01, skill build
I-03 Inference  — Picks the recommended option unless it adds external dependencies.     Evidence: 8/10 choices; rejected npx linter, chose qa-what-if  Confidence: Medium
U-02 Unknown    — Preferred PR size/granularity.   Ask when: first git-it-done on a large change
```

## Report

Respond in the language of the user's latest message (keep technical terms in English).

- **Learn:** "Proposed entries" list → after confirmation, "Saved N entries to <file>; retired M".
- **Apply:** "From your user model:" bullets relevant to the task, plus any "Decided on your behalf" lines.
- **Review:** the model content, grouped by category.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:make-me-clone`): learn/apply/review as asked; don't invoke other skills.

**Orchestrated** (`lazique-stack:lazy-mode` consults it): return a compact profile for the task — relevant Facts and High-confidence Inferences, predicted choices for open decisions, and which decisions qualify as small-decision authority. It informs `lazy-mode`; it never replaces the user's approval gates.

```
### Handoff
- Relevant preferences / quality bar:
- Predicted choices: <decision → prediction (entry IDs, confidence)>
- Small decisions allowed: <list>
- Must ask user: <list>
```

## Failure handling

- **No model yet:** say so; offer to learn from the current conversation.
- **Conflicting entries** (user-level vs project, or two entries): project wins for this project; flag the conflict and propose a resolution.
- **Low evidence:** keep it as a Low-confidence Inference or an Unknown — don't promote it to a Fact.
