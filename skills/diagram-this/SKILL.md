---
name: diagram-this
description: Generate formal, editable diagrams — sequence, ER, flowchart, state machine, swimlane, architecture, architecture delta, data flow, deployment, dependency graph, requirement traceability and user journey — as draw.io (.drawio, editable in diagrams.net) plus .svg, using one shared design system. Use this whenever the user wants a diagram, chart of a process or system, ERD, sequence/flow/state/architecture/deployment picture, swimlane, journey map, or says "draw", "visualize this flow", "diagram the schema", "make a drawio" — even if they only describe a process and ask to "show it". Part of LaziqueStack (lazique-stack:diagram-this). Not for interactive UI prototypes (screen-play) or data charts.
---

# diagram-this — Formal Diagram Generation

Produce diagrams that are correct, consistent and editable: the same visual language every time, so readers learn it once.

A diagram earns its place by making a structure or flow obvious at a glance. That requires two things this skill enforces: **one shared design system** (tokens, roles, shapes — no ad-hoc styling) and **an inspect-and-fix loop** (no overlapping boxes, no overflowing labels, no edges through nodes).

## Supported types

All 12 types are supported: **Sequence, ER, Flowchart, State machine, Swimlane, Architecture, Architecture delta, Data flow, Deployment, Dependency graph, Requirement traceability, User journey.** Each has layout rules in `references/layout-rules.md` — read the section for the type you are drawing.

## Scope

**In scope:** choosing the right diagram type, modeling the content, laying it out, rendering `.drawio` + `.svg`, inspecting and fixing.

**Out of scope (recommend instead):** interactive prototypes/wireframes → `screen-play`; reviewing diagram correctness in depth → `diagram-what-if` (always the recommended next step); inventing the content itself (requirements, schema, API) → `figure-it-out`, `design-the-data`, `design-the-api`. If the source content is missing, say so rather than drawing a guess as fact.

## Pipeline

**Generate → Apply Tokens → Layout → Render → Inspect → Fix → Export**

1. **Generate (content).** Extract elements and relationships from the source (schema, API spec, requirements, process description, code). Use the source's exact names and terms. Anything you had to infer is listed as an assumption, and can be shown with role `muted` or a `note`.
2. **Pick the type.** If the user didn't say, choose the type that answers their question (who talks to whom over time → sequence; what data relates → ER; what happens and in what order → flowchart; who does what → swimlane; lifecycle of one thing → state machine...). One diagram, one question; split big ones rather than cramming.
3. **Apply tokens.** Use only shapes and semantic roles from `references/design-system.md`. Pick the preset: `standard` by default, `presentation` for slides, `dark` if asked.
4. **Layout.** Write a spec JSON (format: `references/spec-format.md`) placing every node per `references/layout-rules.md`. Place deliberately: main path straight, related things close, 8px grid.
5. **Render + inspect.** Run:
   ```bash
   python3 <skill-dir>/scripts/render.py <name>.diagram.json --out <dir>/<name>
   ```
   It writes `<name>.drawio` and `<name>.svg` and prints errors and warnings (overlaps, label overflow, edges crossing nodes, nodes straddling groups, off-grid, missing ids).
6. **Fix.** Adjust the spec and re-run until there are **no errors**, and every remaining warning is fixed or consciously justified. If you can view images, also look at the SVG (e.g. render to PNG) and fix what reads badly — the script catches geometry, not meaning.
7. **Export.** Keep `<name>.diagram.json` (source), `<name>.drawio` (editable — opens in diagrams.net web or desktop), `<name>.svg` (embed in docs). Add another preset only if asked.

Save in the project's docs location (follow conventions; otherwise `docs/diagrams/`).

## Report

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English).

```
## Diagram: <name> (<type>)

### Files
- `docs/diagrams/<name>.drawio` — editable (diagrams.net)
- `docs/diagrams/<name>.svg` — for docs
- `docs/diagrams/<name>.diagram.json` — source spec

### What it shows
<1–3 lines; scope and level of detail>

### Source & Assumptions
- Based on: <files/sections>
- Assumed: <anything inferred, and how it is marked in the diagram>

### Inspection
- Renderer: <0 errors, N warnings — and why remaining warnings are acceptable>

### Suggested Next Step
- `lazique-stack:diagram-what-if` to check logic, completeness and readability
```

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:diagram-this`): stay in scope, don't invoke other skills automatically, recommend next ones, don't widen scope without asking.

**Orchestrated** (called by `lazique-stack:lazy-mode`): use the handed-over source (data model, API, requirements); don't re-ask known facts. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Decisions: <type, preset, level of detail>
- Deliverables: <file paths>
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <renderer inspect output>
- Status: completed | partial | blocked (<reason>)
- Recommended next action: diagram-what-if
```

## Failure handling

- **Python not available:** write the `.drawio` XML and `.svg` by hand following the same tokens and the spec semantics, state that automated inspection did not run, and inspect manually (coordinates for overlaps, label lengths).
- **Too many elements to read** (roughly > 25 nodes): split into an overview plus detail diagrams, and say how they connect.
- **Findings from `diagram-what-if`:** fix the spec, re-render, re-inspect, and report what changed.
