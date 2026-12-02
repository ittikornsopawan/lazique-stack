#!/usr/bin/env python3
"""Self-test for check_template.py: one compliant reply must pass, broken ones must fail."""
from check_template import check

GOOD = """## Analysis: slow quotes
**Problem:** Quotes go out late, so deals are lost.
**Root cause:** deals lost → quotes late → waiting on approval (assumed)
**Objectives:** OBJ-01 quotes go out on time
**Requirements:**
| ID | Requirement | Serves |
|----|-------------|--------|
| FR-01 | Record time per quote stage | OBJ-01 |
| NFR-01 | Every approval is logged | OBJ-01 |
**Constraints:** C-01 sales team of 5
**Questions (≤3, each with my proposed answer):** Q-01 Where do quotes wait? — proposed: approval
**Next:** trace the last 10 late quotes; then lazique-stack:make-a-plan
"""


def failed(text, rc="any"):
    return [n for n, ok, _ in check(text, rc) if not ok]


assert failed(GOOD, "required") == [], failed(GOOD, "required")
assert "starts with '## Analysis:' heading" in failed("Here is my analysis without the template.")
assert "Requirement rows have FR-xx/NFR-xx IDs" in failed(GOOD.replace("| FR-01 |", "| R1 |"))
assert "each question has a proposed answer" in failed(GOOD.replace(" — proposed: approval", ""))
assert "≤3 questions" in failed(GOOD.replace("**Next:**", "Q-02 a? proposed b\nQ-03 c? proposed d\nQ-04 e? proposed f\n**Next:**"))
assert "sections in template order" in failed(GOOD.replace("**Next:** trace the last 10 late quotes; then lazique-stack:make-a-plan\n", "").replace("**Problem:**", "**Next:** x\n**Problem:**"))
assert "no Root cause (nothing is going wrong)" in failed(GOOD, "forbidden")
assert "every requirement Serves an existing OBJ-xx" in failed(GOOD.replace("| OBJ-01 |\n| NFR", "| OBJ-09 |\n| NFR"))
assert "no priority ranking (priority belongs to make-a-plan)" in failed(GOOD.replace("Record time", "Must have: record time"))
print("all self-tests passed")
