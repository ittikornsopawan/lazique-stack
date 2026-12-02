# Layout rules per diagram type

Read only the section for the type you are drawing. All coordinates on the 8px grid; spacing ≥ 48px horizontal / 40px vertical. Shapes and roles: see `spec-format.md` and `design-system.md`.

## Contents
1. Sequence · 2. ER · 3. Flowchart · 4. State machine · 5. Swimlane · 6. Architecture · 7. Architecture delta · 8. Data flow · 9. Deployment · 10. Dependency graph · 11. Requirement traceability · 12. User journey

---

## 1. Sequence
- Participants = `lifeline` nodes in one row at y=0, w=120–160, spaced 200px apart (center to center); order left→right by first involvement (initiating actor leftmost, external systems rightmost, role `external`).
- Lifeline `h` = last message y + 40.
- Messages = edges with explicit `points` `[[x_from, y], [x_to, y]]` where x is the lifeline center (x + w/2); first message y = 80 (or header height + 40 — the header grows to ~56px for two-line labels), then +48 per message (+24 extra before a new phase).
- Calls solid with `arrow`; returns `dashed` with `end: "open"`. Self-call: points `[[cx,y],[cx+40,y],[cx+40,y+24],[cx,y+24]]`.
- Activation bars via `activations` on the receiving lifeline (from call y−8 to return y+8). Stop the message at the bar edge (cx ± 6) when a bar is present.
- Alternatives/loops: a `group` node spanning the involved lifelines with label `alt: <condition>` / `loop: <condition>`.

## 2. ER
- Entities = `table` nodes; rows start with `PK`, `FK`, `UK` markers then name and type; w ≥ longest row × 7.5 + 16.
- Place the most-connected entity in the center column; parents above or left of children; 96px+ between tables so markers and labels fit.
- Relationship edges from parent to child with crow's-foot: `start` = parent side cardinality (`one` / `zero_one`), `end` = child side (`many`, `zero_many`, `one_many`). Label with the verb when not obvious ("places").
- Many-to-many always via a visible join table.

## 3. Flowchart
- Top→bottom main path in one column (x fixed), 40px vertical gaps; branches go right (or left), then rejoin below.
- `terminator` for start/end (role `primary` for start, `success`/`error` for ends), `process` for steps, `decision` (w ≥ 160, h ≥ 96) for questions ending in "?".
- Every edge leaving a decision is labeled (yes/no or the condition). No dead ends: every path reaches an end.
- Loops return to the left/right side of the earlier step via explicit `points`, never through other nodes.

## 4. State machine
- States = `rounded`; initial = small `circle` (24×24, role `primary`); final = `circle` role `success`.
- Arrange states in the order of the normal lifecycle left→right or top→bottom; error/cancel states offset to one side (role `error`/`muted`).
- Every transition edge labeled `event [guard] / action` (guard/action optional). Every non-final state has at least one outgoing transition.

## 5. Swimlane
- Lanes = `group` nodes, full-width horizontal bands (h ≥ 120) stacked vertically, one per role/system; label = actor name.
- Steps placed inside their lane, time flowing left→right with 48px gaps; cross-lane handoffs are vertical/orthogonal edges.
- Every step fully inside one lane (the renderer errors on straddling).

## 6. Architecture (context/container)
- System being designed = `group` role `primary` containing its components; users (`actor`) left/top; external systems (`external`, often `cloud`) right/bottom; data stores (`database`) below their owners.
- Edges labeled with protocol + purpose ("HTTPS: create booking", "events: quote.approved"). Dashed for async.
- Keep to one level of abstraction per diagram.

## 7. Architecture delta
- Same layout as the current architecture so the eye compares positions.
- Role meaning overrides: `success` = added, `warning` = changed, `error` = removed (dashed edges for removed links), `muted` = unchanged.
- Add a legend (`text` or small `group`) stating the color meanings and the baseline it compares to.

## 8. Data flow
- Processes = `rounded`, external entities = `process` role `external`, data stores = `database`. Trust boundaries = dashed `group` labeled with the boundary.
- Every edge labeled with the data that moves (noun), direction from source to destination. No process without input and output.

## 9. Deployment
- Nested `group`s: environment → region/zone → cluster/host → container/service; nodes inside their host.
- Label nodes with runtime and count ("api ×3, node 22"). Network edges labeled with port/protocol. External services role `external`.

## 10. Dependency graph
- Layered: no-dependency items at the bottom (or right), dependents above (or left); edges point from dependent to dependency.
- Highlight cycles with role `error` edges/nodes; critical path role `primary`.

## 11. Requirement traceability
- Columns left→right: Objectives (`OBJ-`) → Requirements (`FR-`/`NFR-`) → Design elements / deliverables → Tests/evidence. One column per x, nodes stacked 16px+ apart.
- Edges left→right only. Uncovered requirements role `error`; covered role `success`.

## 12. User journey
- Stages left→right as `group` columns (Discover → Decide → Use → Support...); steps inside each stage top→bottom.
- Pain points role `error`, delight/success moments role `success`, touchpoints labeled with the channel. Actor at the left edge.
