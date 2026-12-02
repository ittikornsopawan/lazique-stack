---
name: screen-play
description: Build an interactive web prototype or clickable wireframe — screens, states (default, loading, empty, error, filtered, no-results, success), working buttons, search, filters, tabs, dropdowns, clickable table rows, modals and screen-to-screen navigation — as a single self-contained HTML file inside a prototype workspace (screen & state explorer, 16:9 canvas, state/CTA inspector, connect-screens view, full-scale mode). Use this whenever the user wants a prototype, mockup, wireframe, clickable demo, UI flow, "show me what the screens look like", or to validate a user flow before building — even if they only say "mock up the admin page" or "I want to click through it". Part of LaziqueStack (lazique-stack:screen-play). Not for formal diagrams (diagram-this) or production UI code (get-it-done).
---

# screen-play — Interactive Web Prototype & Wireframe

Let people click through the real flow — every screen, every state — before anything is built, so wrong assumptions surface while they're cheap to fix.

**Prototype = UI + State + Interaction + Navigation + Data.** A pretty static screen is not a prototype; the value is in the states (what does it look like while loading, when empty, when it fails?) and in the connections between screens. No real backend is needed unless the user explicitly asks for one.

## Scope

**In scope:** screens, states, interactions (buttons, search, filters, tabs, dropdowns, table rows, modals), navigation between screens, realistic mock data, wireframe or hi-fi styling.

**Out of scope (recommend instead):** formal diagrams (flowchart, sequence…) → `diagram-this` — the prototype doesn't replace them; production UI code → `get-it-done`; unclear requirements → `figure-it-out`; reviewing/stress-testing the flow → `qa-what-if`.

## The workspace (provided — don't rebuild it)

`assets/workspace.html` already contains the full workspace: **left sidebar (220px)** Screen & State Explorer · **center canvas** (~62% width, 16:9) · **right floating dock** (≈200px) with State/CTA Inspector, Connect Screens (in/out links of the current screen) and **Full Scale** (hides sidebar and dock; clear "Exit Full Scale" button and Esc). You only author the screens.

## Method

1. **Inputs.** Use requirements, solution context, user flows, API/data designs, existing UI or brand if present. Ask only for what changes the screens (who the user is, the main task, platform if unclear), once, with proposed answers. Otherwise infer and list assumptions.
2. **Plan the flow** (briefly, in your head or the report): the screens, the states each needs, and the connections. Cover the main task end-to-end plus its failure and empty cases.
3. **Fidelity.** **Wireframe by default** (greyscale tokens already in the template). Go **hi-fi** only when the project has a design system/brand or the user asks — then write a `theme.css` that overrides the `--p-*` tokens with their real values.
4. **Author screens** in a `screens.html` file of `<template>` blocks — format, actions and built-in behaviors in `references/interactions.md` (read it before writing). Use the `p-*` component classes. Every visible control does something: navigate, change state, open a modal, filter, or toast.
5. **Mock data:** realistic, in the user's language (names, amounts, dates, statuses that look like their domain), enough rows to make search/filter meaningful (≈5–10). No lorem ipsum.
6. **Build + check:**
   ```bash
   python3 <skill-dir>/scripts/build.py --screens screens.html --title "<name>" --out <dir>/<name>-prototype.html [--theme theme.css]
   ```
   It writes the single HTML file and runs the static check. Fix every error; fix or justify warnings.
7. **Self-test in a browser** if you have a browser tool: open the file, run `__selftest()` in the page, and click through the main flow (search, filter, row click, modal, back, Full Scale). If no browser tool is available, say the prototype was checked statically only, not clicked through.

Save in the project (follow conventions; otherwise `prototypes/`). Keep `screens.html` (and `theme.css`) next to the output — they are the source for edits.

## Report

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English).

```
## Prototype: <name>

**Open:** `prototypes/<name>-prototype.html` (double-click; works offline, single file)

### Screens & States
| Screen | States | Key interactions |
|--------|--------|------------------|

### Main Flow
<Screen A → B → C, plus failure/empty paths>

### Fidelity
Wireframe | Hi-fi (theme from <source>)

### Assumptions
- ...

### Checks
- Static check: <N errors / warnings>
- Browser self-test: <__selftest result + what you clicked> | not run (no browser available)

### Suggested Next Step
- `lazique-stack:qa-what-if` to challenge the flow; `diagram-this` if a formal flow diagram is needed
```

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:screen-play`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use handed-over requirements and solution context; don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered: <screens/states included and excluded>
- Decisions: <fidelity, flows chosen>
- Deliverables: <file paths>
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <check.py output, __selftest result>
- Status: completed | partial | blocked (<reason>)
- Recommended next action:
```

## Failure handling

- **Python not available:** copy `assets/workspace.html`, replace `__TITLE__`, `__THEME__` and `__SCREENS__` yourself, and report that the static check didn't run.
- **Too many screens** (roughly > 12): prototype the main flow fully and stub the rest as screens with a single `default` state, listed in the report.
- **User asks for a real backend:** confirm scope first; that's beyond a prototype and moves toward `get-it-done`.
