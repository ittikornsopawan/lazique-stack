#!/usr/bin/env python3
"""Real-install trigger test: run `claude -p` per query and record the first Skill the model invokes.

Usage: python3 trigger_test.py queries.json results.json [--workers 5] [--timeout 120]
queries.json: [{"set": "explicit|natural|negative", "query": "...", "expect": "<skill>|null"}]
Pass = (expect is a skill and first Skill call is lazique-stack:<expect>)
       or (expect is null and no lazique-stack skill is invoked).
Detection pattern adapted from skill-creator scripts/run_eval.py (stops the run at the first tool_use).
"""
import json, os, select, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

ANY = "--any" in sys.argv  # --any: don't stop at the first non-Skill tool (tools then really run; -p mode denies writes)
CWD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cwd")  # empty dir: no project skills/CLAUDE.md


def first_skill(query, timeout):
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    p = subprocess.Popen(["claude", "-p", query, "--output-format", "stream-json", "--verbose",
                          "--include-partial-messages"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                         cwd=CWD, env=env)
    buf, tool, acc, t0, before = "", None, "", time.time(), []
    try:
        while time.time() - t0 < timeout:
            if p.poll() is not None and not select.select([p.stdout], [], [], 0)[0]:
                return {"first_tool": None, "skill": None, "note": "exited"}
            if not select.select([p.stdout], [], [], 1.0)[0]:
                continue
            chunk = os.read(p.stdout.fileno(), 8192)
            if not chunk:
                return {"first_tool": None, "skill": None, "note": "eof"}
            buf += chunk.decode("utf-8", "replace")
            while "\n" in buf:
                line, buf = buf.split("\n", 1)
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if ev.get("type") == "stream_event":
                    se = ev.get("event", {})
                    if se.get("type") == "content_block_start" and se.get("content_block", {}).get("type") == "tool_use":
                        tool, acc = se["content_block"].get("name"), ""
                    elif se.get("type") == "content_block_delta" and tool:
                        acc += se.get("delta", {}).get("partial_json", "")
                    elif se.get("type") == "content_block_stop" and tool:
                        skill = None
                        if tool == "Skill":
                            try:
                                skill = json.loads(acc).get("skill")
                            except Exception:
                                skill = acc
                        if ANY and tool != "Skill":
                            before.append(tool); tool = None  # keep going: record the first Skill anywhere in the run
                            continue
                        return {"first_tool": before[0] if before else tool, "skill": skill,
                                "note": ("after " + ",".join(before)) if before else ""}
                    elif se.get("type") == "message_stop" and not tool:
                        pass  # text-only turn; keep reading in case of a later turn
                elif ev.get("type") == "result":
                    txt = str(ev.get("result", ""))
                    if ev.get("is_error") or "Failed to authenticate" in txt or "API Error" in txt:
                        return {"first_tool": None, "skill": None, "note": "ERROR: " + txt[:80]}
                    return {"first_tool": None, "skill": None, "note": "answered without tools"}
        return {"first_tool": None, "skill": None, "note": "timeout"}
    finally:
        if p.poll() is None:
            p.kill()


def main():
    qs = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 5
    timeout = int(sys.argv[sys.argv.index("--timeout") + 1]) if "--timeout" in sys.argv else 120
    os.makedirs(CWD, exist_ok=True)

    def run(q):
        r = first_skill(q["query"], timeout)
        sk = r["skill"] or ""
        if r["note"].startswith("ERROR") or r["note"] == "timeout":
            ok = False  # an errored/timed-out run never counts as a pass, even for negatives
        elif q["expect"]:
            ok = sk in (f"lazique-stack:{q['expect']}", q["expect"])
        else:
            ok = not sk.startswith("lazique-stack:")
        return {**q, **r, "pass": ok}

    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(run, qs))
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for s in ("explicit", "natural", "negative"):
        rs = [r for r in res if r["set"] == s]
        if rs:
            print(f"{s:9} {sum(r['pass'] for r in rs)}/{len(rs)}")
    for r in res:
        if not r["pass"]:
            print(f"FAIL [{r['set']}] expect={r['expect']} got={r['skill'] or r['first_tool'] or r['note']} :: {r['query'][:70]}")


if __name__ == "__main__":
    main()
