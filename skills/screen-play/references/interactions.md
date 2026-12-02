# Authoring screens for the screen-play workspace

You write only `<template>` blocks into a `screens.html` file; `scripts/build.py` drops them into the workspace (sidebar, 16:9 canvas, inspector dock, Full Scale) and runs `scripts/check.py`.

## Screens and states

```html
<template data-screen="orders" data-name="Orders" data-state="default"> …html… </template>
<template data-screen="orders" data-state="loading"> … </template>
<template data-screen="orders" data-state="empty"> … </template>
```

- `data-screen` = id (kebab-case), `data-name` = label shown in the sidebar (put it on the first template of the screen), `data-state` = one of **default, loading, empty, error, filtered, no-results, success**. Give each screen the states that matter for it — a list usually needs default, loading, empty, error, no-results; a form needs default, error, success.
- The first template in the file is the start screen.
- Each state is a complete view (copy the nav/header into each state so it looks real).

## Modals

```html
<template data-modal="confirm-delete"> <h2 class="p-h2">Delete?</h2> … </template>
```
Opened with `data-action="modal:confirm-delete"`; closed with `data-action="close-modal"` or Esc.

## Actions (`data-action` on any element, including `<tr>` and `<option>`)

| Value | Effect |
|---|---|
| `navigate:<screen>` / `navigate:<screen>:<state>` | go to screen (optionally a specific state); pushes history |
| `state:<state>` | switch state of the current screen (e.g. Reload → `state:loading`, Save → `state:success`) |
| `modal:<id>` / `close-modal` | open / close a modal |
| `back` | previous screen |
| `toast:<text>` | show a short message (for actions with no screen change, e.g. "Copied") |

For a `<select>`, put `data-action` on the select (any value) and the real action on each `<option data-action="…">`.

## Built-in behaviors (no JS needed)

- **Search:** `<input data-search="tbody tr">` filters elements matching the selector by text. Add `<div data-no-results hidden>…</div>` to show when nothing matches.
- **Filter:** `<select data-filter="status">` with option values; rows carry `data-status="paid"`; value `all` shows all. Same `data-no-results` element.
- **Tabs:** wrapper `data-tabs`, buttons `class="p-tab" data-tab="x"`, panels `data-panel="x"`.
- **Clickable table rows:** `<tr data-action="navigate:order-detail">`.

## Component classes (wireframe-styled; hi-fi via theme tokens)

`p-nav` (+ `p-brand`), `p-page`, `p-row`, `p-col`, `p-grid`, `p-card`, `p-h1`, `p-h2`, `p-muted`, `p-btn` (+ `primary`, `danger`), `p-input`, `p-select`, `p-table`, `p-tabs`/`p-tab`, `p-badge`, `p-alert` (+ `error`, `success`), `p-empty`, `p-skeleton` (loading bars), `p-img` (image placeholder). Inline styles are fine for one-off layout.

## Hi-fi theme

Pass `--theme theme.css` to build.py, overriding tokens only:
```css
:root{--p-bg:#fff;--p-surface:#F6F8FA;--p-border:#D0D7DE;--p-text:#1F2328;--p-muted:#59636E;
--p-primary:#0E7C66;--p-on-primary:#fff;--p-danger:#CF222E;--p-success:#1A7F37;--p-radius:8px;--p-font:'IBM Plex Sans Thai',sans-serif}
```
Take values from the project's design system/brand; don't invent a brand.

## Checks

- `python3 scripts/check.py prototype.html` — static: missing screens/states/modals, unknown actions, unreachable screens, buttons that do nothing, unfilled placeholders.
- In a browser console: `__selftest()` renders every screen/state and re-validates actions → `{ok, problems}`.
