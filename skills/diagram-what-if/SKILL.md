---
name: diagram-what-if
description: Quality-check diagrams — logical correctness, missing paths, node and connector relationships, sequence order, ER relationships and cardinality, cross-diagram consistency, requirement traceability, visual overlap, readability and layout — against the source material and the shared diagram design system, with Blocker/Major/Minor findings and a Pass/Fail verdict. Use this whenever the user wants a diagram reviewed, asks "is this diagram right?", "did I miss anything in this flow?", "check the ERD against the schema", "does this match the spec?", or after diagram-this produced a diagram. Accepts any format (.drawio, .svg, .diagram.json, Mermaid, PlantUML, images). Part of LaziqueStack (lazique-stack:diagram-what-if). Reviews only; fixing belongs to diagram-this.
---

# diagram-what-if — Diagram Quality Assurance

Find what's wrong with a diagram before someone builds on it: wrong logic, missing paths, mismatches with the source, and anything that makes it hard to read.

A diagram that looks clean but is subtly wrong is dangerous, because people trust pictures. So logic and completeness come first; visual polish second. This skill **reports** — it does not edit the diagram. Fixes go back to `diagram-this` (or whoever owns the diagram), then the diagram comes back here for a recheck.

## Scope

**In scope:** logical correctness, missing paths and dead ends, node and connector relationships, sequence/message order, ER relationships and cardinality, cross-diagram consistency (same names, same relationships across diagrams), requirement traceability, visual overlap, readability, layout, conformance to the shared design system.

**Out of scope:** creating or editing diagrams (`diagram-this`), QA of solutions/specs/code that aren't diagrams (`qa-what-if`), formal evidence verification (`show-me-proof`).

## Inputs

Any diagram format: `.diagram.json` (diagram-this spec), `.drawio`, `.svg`, Mermaid, PlantUML, or an image. Plus, when available, the **source** it should represent: schema, API spec, requirements, process description, code, or other diagrams of the same system.

- **With a source:** check that the diagram is complete and faithful to it (every entity/step/participant/relationship in scope is present and correct; nothing in the diagram contradicts it).
- **Without a source:** check internal consistency and the type's rules, and state clearly in the report that fidelity to a source was **not** verified.

Don't ask for a source you can find yourself — look for it next to the diagram or where the diagram's labels point (schema files, specs, requirement IDs).

## Method

1. **Identify** type, scope and the question the diagram is meant to answer. If the type is wrong for that question (e.g. a flowchart trying to show data relationships), that's a finding.
2. **Automated geometry check** when a diagram-this spec exists:
   ```bash
   python3 <this skill dir>/../diagram-this/scripts/render.py <name>.diagram.json --check-only
   ```
   It reports overlaps, label overflow, edges crossing nodes, nodes straddling groups, off-grid placement and broken references. Convert its output into findings (don't just paste it). For other formats, inspect geometry yourself (read coordinates in .drawio/.svg, or look at the image).
3. **Logic & completeness** by type:
   - Flowchart: one start; every path reaches an end; every decision has all branches labeled; no unreachable steps; loops have exits.
   - Sequence: participants match the source; messages in a causally possible order; every request has its response or a stated async/fire-and-forget; error/alt paths present where the source defines errors; names/paths/status codes match the spec.
   - ER: every table/entity in scope; PK/FK correct; cardinality and optionality match constraints (NOT NULL FK → mandatory side); many-to-many via join entity.
   - State machine: initial and final states; every state reachable; no stuck non-final state; transitions labeled with events.
   - Swimlane/journey/data flow/architecture/deployment/dependency/traceability: apply the corresponding rules in `diagram-this/references/layout-rules.md` (e.g. every data-flow edge carries data; traceability has no uncovered requirement unmarked; dependency graph cycles flagged).
4. **Cross-diagram consistency** when several diagrams of the same system exist: same names for the same things, same relationships, no contradictions.
5. **Readability & design system:** semantic roles used correctly (`diagram-this/references/design-system.md`), labels short and specific, consistent terminology, no color-only meaning, reasonable size (split if > ~25 nodes), title and legend where needed.
6. **Rate** each finding and give a verdict.

## Severity & verdict

- **Blocker** — the diagram is wrong in a way that would mislead a builder (wrong cardinality, missing mandatory path, contradicts the source, unreadable overlap hiding content).
- **Major** — important omission or ambiguity (unlabeled decision branch, missing error path the source defines, inconsistent naming across diagrams).
- **Minor** — polish (spacing, off-grid, wording, label length).

**Verdict:** **Fail** if any Blocker or Major; **Pass with notes** if only Minor; **Pass** if none. Never Pass a diagram you couldn't actually inspect — say what you couldn't check.

## Report format

Respond in the language of the user's latest message — not the language of input files or earlier skill outputs (keep technical terms in English).

```
## Diagram Review: <name> (<type>) — Verdict: Pass | Pass with notes | Fail

**Compared against:** <source files> | "no source — fidelity not verified"
**Checks run:** <render.py --check-only result / manual geometry / visual view>

### Findings
| ID | Severity | Category | Where | Problem | Suggested fix |
|----|----------|----------|-------|---------|---------------|
| D-01 | Blocker | ER cardinality | edge users→orders | Shown 1:1, schema has FK without UNIQUE (1:N) | end marker → zero_many |

### Not Checked
- <what couldn't be verified and why>

### Next Step
- Fix via `lazique-stack:diagram-this` (findings D-01…), then re-run `diagram-what-if` to recheck.
```

Suggested fixes should be concrete enough to apply directly (node/edge ids and values when a spec exists).

## Recheck

When reviewing a revised diagram, list each previous finding as **Fixed / Not fixed / Partially fixed**, then any new findings, then the new verdict.

## Standalone vs orchestrated

**Standalone** (user called `lazique-stack:diagram-what-if`): review only; don't edit the diagram and don't invoke other skills automatically; recommend `diagram-this` for fixes.

**Orchestrated** (called by `lazique-stack:lazy-mode`, typically `diagram-this → diagram-what-if → fix → recheck`): use the handed-over diagram and source. Return the report plus:

```
### Handoff
- Objective:
- Scope covered / not covered:
- Verdict:
- Findings: <IDs by severity>
- Assumptions (unverified):
- Dependencies:
- Open issues:
- Evidence: <checks run, sources compared>
- Status: completed | partial | blocked (<reason>)
- Recommended next action: <diagram-this fix D-xx | none>
```

## Failure handling

- **Can't open/parse the format:** say so, review what you can (e.g. from an image), and lower confidence explicitly.
- **Source and diagram disagree, unclear which is right:** report as Major with both versions; don't assume the diagram is wrong if the source may be outdated.
- **Diagram is fine but answers the wrong question:** report as Major with the better diagram type.
