#!/usr/bin/env python3
"""Build a screen-play prototype from the bundled workspace template, then run the static check.

Usage:
  python3 build.py --screens screens.html --title "Orders admin" --out prototype.html [--theme theme.css]

screens.html holds only the <template data-screen…> / <template data-modal…> blocks.
theme.css (optional, hi-fi) overrides --p-* tokens, e.g. :root{--p-primary:#0E7C66;--p-radius:8px}
Exit code 1 if the check finds errors.
"""
import argparse, os, subprocess, sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--screens", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--theme")
    a = ap.parse_args()
    tpl = open(os.path.join(HERE, "..", "assets", "workspace.html"), encoding="utf-8").read()
    screens = open(a.screens, encoding="utf-8").read()
    theme = open(a.theme, encoding="utf-8").read() if a.theme else ""
    html = tpl.replace("__TITLE__", escape(a.title)).replace("__THEME__", theme).replace("__SCREENS__", screens)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(html)
    print(f"wrote {a.out}")
    sys.exit(subprocess.call([sys.executable, os.path.join(HERE, "check.py"), a.out]))


if __name__ == "__main__":
    main()
