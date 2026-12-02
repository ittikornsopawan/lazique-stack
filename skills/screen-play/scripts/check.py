#!/usr/bin/env python3
"""Static check of a screen-play prototype HTML: screens, states, modals and every data-action reference.

Usage: python3 check.py prototype.html
Prints a summary, errors and warnings. Exit 1 on errors. Stdlib only.
"""
import sys
from html.parser import HTMLParser

KNOWN_STATES = {"default", "loading", "empty", "error", "filtered", "no-results", "success"}
ACTIONS = {"navigate", "state", "modal", "close-modal", "back", "toast"}


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.screens, self.modals, self.actions = {}, set(), []
        self.ctx = []  # stack of (screen, state) or ("modal", id) for open templates
        self.unfilled = []
        self.counts = {"search": 0, "filter": 0, "tabs": 0, "rows": 0}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "template":
            if "data-screen" in a:
                s = self.screens.setdefault(a["data-screen"], {"name": a.get("data-name"), "states": []})
                s["name"] = a.get("data-name") or s["name"]
                s["states"].append(a.get("data-state", "default"))
                self.ctx.append((a["data-screen"], a.get("data-state", "default")))
            elif "data-modal" in a:
                self.modals.add(a["data-modal"])
                self.ctx.append(("modal", a["data-modal"]))
            else:
                self.ctx.append(None)
            return
        where = self.ctx[-1] if self.ctx else None
        if "data-action" in a:
            self.actions.append((where, a["data-action"], tag))
            if tag == "tr":
                self.counts["rows"] += 1
        if "data-search" in a:
            self.counts["search"] += 1
        if "data-filter" in a:
            self.counts["filter"] += 1
        if "data-tabs" in a:
            self.counts["tabs"] += 1
        if tag in ("button", "a") and "data-action" not in a and where and "data-tab" not in a and a.get("type") != "submit":
            self.dead = getattr(self, "dead", [])
            self.dead.append((where, tag))

    def handle_endtag(self, tag):
        if tag == "template" and self.ctx:
            self.ctx.pop()

    def handle_data(self, data):
        for marker in ("__TITLE__", "__SCREENS__", "__THEME__"):
            if marker in data:
                self.unfilled.append(marker)


def main():
    path = sys.argv[1]
    p = P()
    p.feed(open(path, encoding="utf-8").read())
    errors, warnings = [], []
    if p.unfilled:
        errors.append(f"template placeholders not filled: {sorted(set(p.unfilled))}")
    if not p.screens:
        errors.append("no <template data-screen> found")
    for sid, s in p.screens.items():
        dup = {x for x in s["states"] if s["states"].count(x) > 1}
        if dup:
            errors.append(f"screen '{sid}' has duplicate states {sorted(dup)}")
        for st in s["states"]:
            if st not in KNOWN_STATES:
                warnings.append(f"screen '{sid}' uses non-standard state '{st}'")
        if not s["name"]:
            warnings.append(f"screen '{sid}' has no data-name")
    reached = set(list(p.screens)[:1])
    for where, spec, tag in p.actions:
        loc = f"{where[0]}:{where[1]}" if where else "outside templates"
        parts = spec.split(":")
        k = parts[0]
        if k not in ACTIONS:
            errors.append(f"{loc}: unknown action '{spec}' on <{tag}>")
        elif k == "navigate":
            if len(parts) < 2 or parts[1] not in p.screens:
                errors.append(f"{loc}: navigate to missing screen '{spec}'")
            else:
                reached.add(parts[1])
                if len(parts) > 2 and parts[2] not in p.screens[parts[1]]["states"]:
                    errors.append(f"{loc}: navigate to missing state '{spec}'")
        elif k == "state":
            if where and where[0] != "modal" and (len(parts) < 2 or parts[1] not in p.screens[where[0]]["states"]):
                errors.append(f"{loc}: switch to missing state '{spec}'")
        elif k == "modal" and (len(parts) < 2 or parts[1] not in p.modals):
            errors.append(f"{loc}: open missing modal '{spec}'")
    for sid in p.screens:
        if sid not in reached:
            warnings.append(f"screen '{sid}' is not reachable by any navigate action (only via the sidebar)")
    for where, tag in getattr(p, "dead", []):
        warnings.append(f"{where[0]}:{where[1]}: <{tag}> without data-action does nothing")
    n_states = sum(len(s["states"]) for s in p.screens.values())
    print(f"check: {len(p.screens)} screens, {n_states} states, {len(p.modals)} modals, {len(p.actions)} actions, "
          f"search={p.counts['search']} filter={p.counts['filter']} tabs={p.counts['tabs']} row-links={p.counts['rows']}")
    print(f"check: {len(errors)} error(s), {len(warnings)} warning(s)")
    for m in errors:
        print("ERROR  ", m)
    for m in warnings:
        print("WARN   ", m)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
