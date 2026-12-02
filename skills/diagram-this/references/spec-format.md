# Diagram spec format (input to scripts/render.py)

One JSON file describes one diagram. Layout is **explicit**: you place every node (x, y, w, h) following `layout-rules.md`; the script renders and inspects, it does not auto-layout. Coordinates are in px, origin top-left of the drawing area, and should sit on the 8px grid.

```json
{
  "title": "Optional title shown above the diagram",
  "type": "flowchart",            // informational + enables type-specific checks (sequence)
  "preset": "standard",           // standard | dark | presentation (CLI --preset overrides)
  "nodes": [ ... ],
  "edges": [ ... ]
}
```

## Nodes

| Field | Required | Notes |
|---|---|---|
| `id` | yes | unique |
| `label` | no | `\n` for line breaks |
| `shape` | no (default `rounded`) | see below |
| `role` | no (default `default`) | `default`, `primary`, `success`, `warning`, `error`, `external`, `muted`, `group` — semantic color, never decoration |
| `x`,`y`,`w`,`h` | yes | box; for `actor` the label is drawn below the box |
| `rows` | `table` only | list of strings, e.g. `"PK id bigint"`; needs `h >= 32 + 24 * len(rows)` |
| `activations` | `lifeline` only | list of `[y_start, y_end]` (absolute y) for activation bars |

Shapes: `process` (square rect), `rounded` (rounded rect, default), `terminator` (pill — start/end), `decision` (diamond), `database` (cylinder), `document`, `cloud` (external/boundary, dashed pill), `note` (folded corner), `actor` (stick figure), `circle` (state start/end, junctions), `text` (label only), `group` (dashed container: lanes, boundaries, environments — draw it large enough to fully contain its members), `lifeline` (sequence participant: head box + dashed line down to y+h), `table` (ER entity: header + rows).

## Edges

| Field | Notes |
|---|---|
| `id` | optional (auto `e1`, `e2`...) |
| `from`, `to` | node ids — the script routes an orthogonal connector between them |
| `points` | explicit polyline `[[x,y], ...]` — use for sequence messages, self-loops, and to route around nodes. When given, from/to are only metadata |
| `label` | text on the longest segment |
| `style` | `solid` (default) or `dashed` (returns, async, optional, dependency) |
| `start`, `end` | markers: `none`, `arrow`, `open`, `diamond`, `one`, `many`, `zero_one`, `zero_many`, `one_many` (crow's foot). Defaults: start `none`, end `arrow` |

## Commands

```bash
python3 scripts/render.py spec.json --out docs/diagrams/name            # writes name.svg + name.drawio, then inspects
python3 scripts/render.py spec.json --out docs/diagrams/name-dark --preset dark
python3 scripts/render.py spec.json --check-only                       # inspect without writing
```

Exit code 1 = errors (overlap, missing ids, node straddling a group border...). Warnings = likely problems (label overflow, edge crossing a node, off-grid, too close). Fix the spec and re-run until there are no errors and no warnings you can't justify.

Keep the spec file next to the outputs (e.g. `name.diagram.json`) — it is the source for future edits.
