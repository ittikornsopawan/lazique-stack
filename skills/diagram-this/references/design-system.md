# Shared Diagram Design System

Single source of truth: `assets/tokens.json` (the renderer reads it). This page explains the rules. `diagram-what-if` checks diagrams against them.

## Global tokens (all presets)

| Token | Value | Rule |
|---|---|---|
| Font | Inter, Noto Sans Thai, sans-serif | Thai and Latin in one family stack |
| Grid | 8px | every x, y, w, h is a multiple of 8 |
| Radius | 8px | rounded nodes; tables/lifeline heads 4px |
| Min node | 120 × 48 | except text, circle, actor, lifeline |
| Spacing | 48px horizontal, 40px vertical between nodes | minimum; never closer than 16px |
| Canvas margin | 32px | added by the renderer |
| Lifeline head | 40px | sequence participants |
| Table header / row | 32px / 24px | ER entities |

## Presets

| Preset | Use | Font | Stroke |
|---|---|---|---|
| `standard` | default: docs, specs, reviews | 13px | 1.5 |
| `dark` | dark-mode docs/slides | 13px | 1.5 |
| `presentation` | slides, screen sharing | 16px, title 24px | 2 |

Presets only swap token values. Never invent new colors or sizes inside a diagram — if something needs a new token, add it to `tokens.json` deliberately.

## Semantic roles (color has meaning)

| Role | Meaning |
|---|---|
| `default` | ordinary step / component / entity |
| `primary` | the subject of the diagram, entry point, the system being designed |
| `success` | happy-path outcome, completed state |
| `warning` | needs attention: manual step, approval, pending |
| `error` | failure path, rejected, error state |
| `external` | outside our control: third-party system, external actor/service |
| `muted` | out of scope, deprecated, unchanged context |
| `group` | containers, lanes, boundaries |

Rules: one `primary` focus per diagram where possible; never use color alone to carry meaning that the label doesn't also say; keep the same role for the same thing across related diagrams.

## Connectors

- Solid = synchronous call / main flow / relationship. Dashed = return, async, optional, dependency.
- Arrowhead `arrow` for flow/calls, `open` for returns, crow's-foot markers only in ER.
- Orthogonal routing; avoid crossing nodes; minimize crossings between edges; label every branch leaving a decision.

## Typography & labels

- Labels are short and specific: verb + object for steps ("Validate quote"), nouns for things ("Billing API").
- Sentence case. No trailing periods. Use `\n` rather than letting text overflow.
- Same term for the same thing across all diagrams (use the project's glossary/requirements wording).
