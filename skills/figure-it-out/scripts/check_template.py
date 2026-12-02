#!/usr/bin/env python3
"""Deterministic check that a figure-it-out reply follows the SKILL.md template.

Usage: python3 check_template.py response.md [--root-cause required|forbidden|any]
Exit 0 = all checks pass, 1 = at least one FAIL. Stdlib only.
Checks structure only; whether numbers are invented still needs a human/LLM grader.
"""
import re, sys

ORDER = ["Problem", "Root cause", "Objectives", "Requirements", "Constraints",
         "Assumptions", "Success criteria", "Questions", "Next"]
REQUIRED = {"Problem", "Objectives", "Requirements", "Next"}
ID_PREFIX = {"Objectives": "OBJ", "Constraints": "C", "Assumptions": "A",
             "Success criteria": "SC", "Questions": "Q"}


def analysis_block(text):
    """The template part: from '## Analysis:' up to the next '## ' heading (a deliverable may follow)."""
    m = re.search(r"^## Analysis:.*$", text, re.M)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def split_sections(block):
    """Map section label -> its text (same line + following lines until the next **Label:**)."""
    pat = re.compile(r"^\*\*(" + "|".join(re.escape(s) for s in ORDER) + r")\b[^*]*\*\*(.*)$", re.M)
    hits = list(pat.finditer(block))
    out = []
    for i, h in enumerate(hits):
        end = hits[i + 1].start() if i + 1 < len(hits) else len(block)
        out.append((h.group(1), (h.group(2) + "\n" + block[h.end():end]).strip()))
    return out


def check(text, root_cause="any"):
    res = []
    add = lambda name, ok, why="": res.append((name, ok, why))
    block = analysis_block(text)
    add("starts with '## Analysis:' heading", block is not None)
    if block is None:
        return res
    secs = split_sections(block)
    names = [n for n, _ in secs]
    body = dict(secs)

    missing = REQUIRED - set(names)
    add("required sections present (Problem, Objectives, Requirements, Next)", not missing, f"missing {sorted(missing)}" if missing else "")
    dup = sorted({n for n in names if names.count(n) > 1})
    add("no duplicated section", not dup, f"duplicated {dup}" if dup else "")
    idx = [ORDER.index(n) for n in names]
    add("sections in template order", idx == sorted(idx), f"got {names}")

    if root_cause == "required":
        add("Root cause present (something is going wrong)", "Root cause" in body)
    elif root_cause == "forbidden":
        add("no Root cause (nothing is going wrong)", "Root cause" not in body)
    if "Root cause" in body:
        rc = body["Root cause"]
        add("Root cause is a chain (≥2 '→')", rc.count("→") >= 2, f"{rc.count('→')} arrows")
        add("Root cause labelled assumed/evidenced", bool(re.search(r"assum|evidenc", rc, re.I)))

    objs = set(re.findall(r"\bOBJ-\d+\b", body.get("Objectives", "")))
    add("Objectives use OBJ-xx IDs", bool(objs))

    req = body.get("Requirements", "")
    add("Requirements has table header | ID | Requirement | Serves |",
        bool(re.search(r"^\|\s*ID\s*\|\s*Requirement\s*\|\s*Serves\s*\|", req, re.M)))
    rows = [r for r in re.findall(r"^\|([^|\n]+)\|[^|\n]*\|([^|\n]*)\|", req, re.M)
            if not re.match(r"\s*(ID|-+)\s*$", r[0])]
    bad_ids = [r[0].strip() for r in rows if not re.fullmatch(r"(FR|NFR)-\d+", r[0].strip())]
    add("Requirement rows have FR-xx/NFR-xx IDs", bool(rows) and not bad_ids, f"bad {bad_ids}" if bad_ids else ("no rows" if not rows else ""))
    add("at least one FR-xx", any(r[0].strip().startswith("FR-") for r in rows))
    unlinked = [r[0].strip() for r in rows if not (set(re.findall(r"\bOBJ-\d+\b", r[1])) & objs)]
    add("every requirement Serves an existing OBJ-xx", bool(rows) and not unlinked, f"unlinked {unlinked}" if unlinked else "")

    for sec, pre in ID_PREFIX.items():
        if sec in body and sec != "Objectives":
            add(f"{sec} use {pre}-xx IDs", bool(re.search(rf"\b{pre}-\d+\b", body[sec])))

    qs = re.findall(r"\bQ-\d+\b[^\n]*", body.get("Questions", ""))
    add("≤3 questions", len(set(re.findall(r"\bQ-\d+\b", body.get("Questions", "")))) <= 3, f"{len(qs)} questions")
    noprop = [q[:5] for q in qs if not re.search(r"propos", q, re.I)]
    add("each question has a proposed answer", not noprop, f"missing on {noprop}" if noprop else "")

    add("no priority ranking (priority belongs to make-a-plan)",
        not re.search(r"MoSCoW|\bMust[- ]have\b|\bShould[- ]have\b|\|\s*Priority\s*\|", block, re.I))
    add("Next is not empty", bool(body.get("Next", "").strip()))
    return res


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    rc = sys.argv[sys.argv.index("--root-cause") + 1] if "--root-cause" in sys.argv else "any"
    res = check(open(sys.argv[1], encoding="utf-8").read(), rc)
    for name, ok, why in res:
        print(f"{'PASS' if ok else 'FAIL'}  {name}{('  — ' + why) if why and not ok else ''}")
    fails = sum(not ok for _, ok, _ in res)
    print(f"{len(res) - fails}/{len(res)} checks passed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
