#!/usr/bin/env python3
"""Render a diagram spec (JSON) to .drawio and .svg using the shared design tokens, and inspect it.

Usage:
  python3 render.py spec.json --out path/to/name [--preset standard|dark|presentation] [--check-only]

Writes path/to/name.drawio and path/to/name.svg, then prints an inspection report.
Exit code 0 = no errors (warnings allowed), 1 = errors found (fix the spec and re-run).
Stdlib only. See references/spec-format.md for the spec format.
"""
import argparse, json, math, os, sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
TOKENS = json.load(open(os.path.join(HERE, "..", "assets", "tokens.json"), encoding="utf-8"))
G = TOKENS["global"]

SHAPES = {"process", "rounded", "terminator", "decision", "database", "actor", "note",
          "table", "group", "lifeline", "text", "circle", "document", "cloud"}
MARKERS = {"arrow", "open", "none", "one", "many", "zero_one", "zero_many", "one_many", "diamond"}
DRAWIO_MARKER = {"arrow": "block", "open": "open", "none": "none", "one": "ERmandOne", "many": "ERmany",
                 "zero_one": "ERzeroToOne", "zero_many": "ERzeroToMany", "one_many": "ERoneToMany",
                 "diamond": "diamond"}


def text_width(s, size):
    # shortcut: average glyph width ~0.6em (Thai/Latin mix); good enough to flag overflow, not to typeset.
    return max((len(line) for line in str(s).split("\n")), default=0) * size * 0.55


def head_h(n, fs):
    # lifeline header grows with multi-line labels
    return max(G["lifeline_head"], int((str(n.get("label", "")).count("\n") + 1) * fs * 1.3 + 14))


def node_box(n):
    return n["x"], n["y"], n["x"] + n["w"], n["y"] + n["h"]


def overlaps(a, b, gap=0):
    ax1, ay1, ax2, ay2 = node_box(a)
    bx1, by1, bx2, by2 = node_box(b)
    return ax1 < bx2 + gap and bx1 < ax2 + gap and ay1 < by2 + gap and by1 < ay2 + gap


def contains(outer, inner):
    ox1, oy1, ox2, oy2 = node_box(outer)
    ix1, iy1, ix2, iy2 = node_box(inner)
    return ox1 <= ix1 and oy1 <= iy1 and ix2 <= ox2 and iy2 <= oy2


# ---------------------------------------------------------------- spec normalisation + checks

def normalise(spec):
    errors, warnings = [], []
    nodes = spec.get("nodes", [])
    ids = set()
    for n in nodes:
        if "id" not in n:
            errors.append(f"node without id: {n}")
            continue
        if n["id"] in ids:
            errors.append(f"duplicate node id '{n['id']}'")
        ids.add(n["id"])
        n.setdefault("shape", "rounded")
        n.setdefault("role", "group" if n["shape"] == "group" else "default")
        n.setdefault("label", "")
        if n["shape"] not in SHAPES:
            errors.append(f"node '{n['id']}': unknown shape '{n['shape']}'")
        for k in ("x", "y", "w", "h"):
            if k not in n:
                errors.append(f"node '{n['id']}': missing {k} (layout is explicit; see references/layout-rules.md)")
        if n["shape"] == "table":
            n.setdefault("rows", [])
            need = G["table_header"] + G["table_row"] * len(n["rows"])
            if "h" in n and n["h"] < need:
                warnings.append(f"node '{n['id']}': table height {n['h']} < {need} needed for {len(n['rows'])} rows — set h >= {need}")
    for i, e in enumerate(spec.get("edges", [])):
        e.setdefault("id", f"e{i+1}")
        for end in ("from", "to"):
            if end in e and e[end] not in ids:
                errors.append(f"edge '{e['id']}': {end} '{e[end]}' is not a node id")
        if "points" not in e and not ("from" in e and "to" in e):
            errors.append(f"edge '{e['id']}': needs from+to or explicit points")
        for m in ("start", "end"):
            v = e.get(m, "none" if m == "start" else "arrow")
            e[m] = v
            if v not in MARKERS:
                errors.append(f"edge '{e['id']}': unknown {m} marker '{v}'")
        e.setdefault("style", "solid")
    return errors, warnings


def inspect(spec, preset):
    errors, warnings = [], []
    fs = preset["font_size"]
    nodes = [n for n in spec["nodes"] if all(k in n for k in ("x", "y", "w", "h"))]
    mw, mh = G["min_node"]
    for n in nodes:
        if n["x"] < 0 or n["y"] < 0:
            errors.append(f"node '{n['id']}' has negative position")
        if n["shape"] not in ("text", "group", "lifeline", "actor", "circle") and (n["w"] < mw or n["h"] < mh) and n["shape"] != "table":
            warnings.append(f"node '{n['id']}' smaller than min {mw}x{mh}")
        if n["shape"] in ("text", "group", "lifeline"):
            pass
        elif n["shape"] == "table":
            longest = max([n["label"]] + [str(r) for r in n["rows"]], key=len)
            if text_width(longest, fs) + 2 * 8 > n["w"]:
                warnings.append(f"node '{n['id']}': text '{longest[:30]}' likely overflows width {n['w']} (need ~{int(text_width(longest, fs)) + 16})")
        else:
            usable = n["w"] - 2 * 8 if n["shape"] != "decision" else n["w"] * 0.7
            if text_width(n["label"], fs) > usable:
                warnings.append(f"node '{n['id']}': label likely overflows width {n['w']} (need ~{int(text_width(n['label'], fs) + (2*8 if n["shape"]!="decision" else n["w"]*0.3))}) — widen or add line breaks")
        if n["x"] % G["grid"] or n["y"] % G["grid"]:
            warnings.append(f"node '{n['id']}' not on {G['grid']}px grid")
    solid = [n for n in nodes if n["shape"] not in ("group", "text", "lifeline")]
    for i, a in enumerate(solid):
        for b in solid[i + 1:]:
            if overlaps(a, b):
                errors.append(f"nodes '{a['id']}' and '{b['id']}' overlap")
            elif overlaps(a, b, gap=16):
                warnings.append(f"nodes '{a['id']}' and '{b['id']}' are closer than 16px")
    groups = [n for n in nodes if n["shape"] == "group"]
    for g in groups:
        for n in solid:
            if overlaps(g, n) and not contains(g, n):
                errors.append(f"node '{n['id']}' straddles the border of group '{g['id']}'")
    by_id = {n["id"]: n for n in nodes}
    for e in spec.get("edges", []):
        pts = edge_points(e, by_id)
        if not pts:
            continue
        for n in solid:
            if n["id"] in (e.get("from"), e.get("to")):
                continue
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                if segment_hits_box((x1, y1), (x2, y2), node_box(n)):
                    warnings.append(f"edge '{e['id']}' crosses node '{n['id']}' — add waypoints or move nodes")
                    break
    if spec.get("type") in ("sequence",):
        for e in spec.get("edges", []):
            if e.get("points") and len(e["points"]) == 2 and e["points"][0][1] != e["points"][1][1]:
                warnings.append(f"sequence message '{e['id']}' is not horizontal")
    return errors, warnings


def segment_hits_box(p, q, box, pad=2):
    x1, y1, x2, y2 = box
    x1, y1, x2, y2 = x1 + pad, y1 + pad, x2 - pad, y2 - pad
    (px, py), (qx, qy) = p, q
    if px == qx:  # vertical
        return x1 < px < x2 and min(py, qy) < y2 and max(py, qy) > y1
    if py == qy:  # horizontal
        return y1 < py < y2 and min(px, qx) < x2 and max(px, qx) > x1
    # diagonal: sample
    for t in range(1, 20):
        sx, sy = px + (qx - px) * t / 20, py + (qy - py) * t / 20
        if x1 < sx < x2 and y1 < sy < y2:
            return True
    return False


# ---------------------------------------------------------------- geometry

def anchor(n, side):
    x1, y1, x2, y2 = node_box(n)
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    return {"l": (x1, cy), "r": (x2, cy), "t": (cx, y1), "b": (cx, y2)}[side]


def edge_points(e, by_id):
    if "points" in e:
        return [tuple(p) for p in e["points"]]
    a, b = by_id.get(e["from"]), by_id.get(e["to"])
    if not a or not b:
        return None
    ax1, ay1, ax2, ay2 = node_box(a)
    bx1, by1, bx2, by2 = node_box(b)
    # aligned ranges → straight line
    ox1, ox2 = max(ax1, bx1), min(ax2, bx2)
    if ox2 - ox1 >= 16 and (by1 >= ay2 or ay1 >= by2):
        x = (ox1 + ox2) / 2
        return [(x, ay2), (x, by1)] if by1 >= ay2 else [(x, ay1), (x, by2)]
    oy1, oy2 = max(ay1, by1), min(ay2, by2)
    if oy2 - oy1 >= 16 and (bx1 >= ax2 or ax1 >= bx2):
        y = (oy1 + oy2) / 2
        return [(ax2, y), (bx1, y)] if bx1 >= ax2 else [(ax1, y), (bx2, y)]
    acx, acy = (ax1 + ax2) / 2, (ay1 + ay2) / 2
    bcx, bcy = (bx1 + bx2) / 2, (by1 + by2) / 2
    if abs(bcx - acx) >= abs(bcy - acy):  # horizontal Z
        s = anchor(a, "r" if bcx > acx else "l")
        t = anchor(b, "l" if bcx > acx else "r")
        mx = (s[0] + t[0]) / 2
        return [s, (mx, s[1]), (mx, t[1]), t]
    s = anchor(a, "b" if bcy > acy else "t")
    t = anchor(b, "t" if bcy > acy else "b")
    my = (s[1] + t[1]) / 2
    return [s, (s[0], my), (t[0], my), t]


# ---------------------------------------------------------------- SVG

def svg_text(x, y, s, size, color, weight="normal", anchor_="middle"):
    lines = str(s).split("\n")
    lh = size * 1.3
    y0 = y - (len(lines) - 1) * lh / 2
    out = []
    for i, line in enumerate(lines):
        out.append(f'<text x="{x:.1f}" y="{y0 + i*lh:.1f}" font-size="{size}" fill="{color}" font-weight="{weight}" '
                   f'text-anchor="{anchor_}" dominant-baseline="central">{escape(line)}</text>')
    return "".join(out)


def svg_markers(color, sw):
    c = color
    return f"""<defs>
<marker id="m-arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>
<marker id="m-open" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10" fill="none" stroke="{c}" stroke-width="1.5"/></marker>
<marker id="m-diamond" viewBox="0 0 14 10" refX="14" refY="5" markerWidth="12" markerHeight="9" orient="auto-start-reverse"><path d="M0,5 L7,0 L14,5 L7,10 z" fill="{c}"/></marker>
<marker id="m-one" viewBox="0 0 16 16" refX="16" refY="8" markerWidth="14" markerHeight="14" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="M8,2 L8,14 M12,2 L12,14" stroke="{c}" stroke-width="{sw}" fill="none"/></marker>
<marker id="m-many" viewBox="0 0 16 16" refX="16" refY="8" markerWidth="14" markerHeight="14" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="M4,8 L16,2 M4,8 L16,8 M4,8 L16,14" stroke="{c}" stroke-width="{sw}" fill="none"/></marker>
<marker id="m-one_many" viewBox="0 0 20 16" refX="20" refY="8" markerWidth="18" markerHeight="14" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="M4,2 L4,14 M8,8 L20,2 M8,8 L20,8 M8,8 L20,14" stroke="{c}" stroke-width="{sw}" fill="none"/></marker>
<marker id="m-zero_many" viewBox="0 0 24 16" refX="24" refY="8" markerWidth="22" markerHeight="14" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><circle cx="5" cy="8" r="4" fill="none" stroke="{c}" stroke-width="{sw}"/><path d="M12,8 L24,2 M12,8 L24,8 M12,8 L24,14" stroke="{c}" stroke-width="{sw}" fill="none"/></marker>
<marker id="m-zero_one" viewBox="0 0 20 16" refX="20" refY="8" markerWidth="18" markerHeight="14" orient="auto-start-reverse" markerUnits="userSpaceOnUse"><circle cx="5" cy="8" r="4" fill="none" stroke="{c}" stroke-width="{sw}"/><path d="M15,2 L15,14" stroke="{c}" stroke-width="{sw}" fill="none"/></marker>
</defs>"""


def svg_node(n, p):
    role = p["roles"].get(n["role"], p["roles"]["default"])
    f, s, sw, fs, tc = role["fill"], role["stroke"], p["stroke_width"], p["font_size"], p["text"]
    x, y, w, h = n["x"], n["y"], n["w"], n["h"]
    cx, cy = x + w / 2, y + h / 2
    r = G["radius"]
    shp = n["shape"]
    out = []
    if shp == "process":
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
    elif shp == "rounded":
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
    elif shp == "terminator":
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
    elif shp == "circle":
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="{h/2}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
    elif shp == "decision":
        out.append(f'<polygon points="{cx},{y} {x+w},{cy} {cx},{y+h} {x},{cy}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
    elif shp == "database":
        e = min(12, h / 5)
        out.append(f'<path d="M{x},{y+e} A{w/2},{e} 0 0 0 {x+w},{y+e} L{x+w},{y+h-e} A{w/2},{e} 0 0 1 {x},{y+h-e} Z" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
        out.append(f'<ellipse cx="{cx}" cy="{y+e}" rx="{w/2}" ry="{e}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
        cy += e / 2
    elif shp == "document":
        wv = h * 0.12
        out.append(f'<path d="M{x},{y} L{x+w},{y} L{x+w},{y+h-wv} Q{x+w*0.75},{y+h-2*wv} {cx},{y+h-wv} T{x},{y+h-wv} Z" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
        cy -= wv / 2
    elif shp == "cloud":
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-dasharray="2 3"/>')
    elif shp == "note":
        k = 12
        out.append(f'<path d="M{x},{y} L{x+w-k},{y} L{x+w},{y+k} L{x+w},{y+h} L{x},{y+h} Z" fill="{p["roles"]["warning"]["fill"]}" stroke="{s}" stroke-width="{sw}"/>')
        out.append(f'<path d="M{x+w-k},{y} L{x+w-k},{y+k} L{x+w},{y+k}" fill="none" stroke="{s}" stroke-width="{sw}"/>')
    elif shp == "actor":
        hr = min(w, h) * 0.12
        top = y + 2
        out.append(f'<circle cx="{cx}" cy="{top+hr}" r="{hr}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
        body = h * 0.55
        out.append(f'<path d="M{cx},{top+2*hr} L{cx},{top+body} M{cx-w*0.25},{top+2*hr+body*0.2} L{cx+w*0.25},{top+2*hr+body*0.2} '
                   f'M{cx},{top+body} L{cx-w*0.2},{top+body+hr*2.5} M{cx},{top+body} L{cx+w*0.2},{top+body+hr*2.5}" stroke="{s}" stroke-width="{sw}" fill="none"/>')
        out.append(svg_text(cx, y + h + fs, n["label"], fs, tc))
        return "".join(out)
    elif shp == "group":
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-dasharray="6 4"/>')
        out.append(svg_text(x + 12, y + 16, n["label"], fs, p["muted_text"], "600", "start"))
        return "".join(out)
    elif shp == "text":
        out.append(svg_text(cx, cy, n["label"], fs, tc))
        return "".join(out)
    elif shp == "lifeline":
        hh = head_h(n, fs)
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="4" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
        out.append(svg_text(cx, y + hh / 2, n["label"], fs, tc, "600"))
        out.append(f'<line x1="{cx}" y1="{y+hh}" x2="{cx}" y2="{y+h}" stroke="{s}" stroke-width="{sw}" stroke-dasharray="6 4"/>')
        for a in n.get("activations", []):  # [y_start, y_end]
            out.append(f'<rect x="{cx-6}" y="{a[0]}" width="12" height="{a[1]-a[0]}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
        return "".join(out)
    elif shp == "table":
        th, rh = G["table_header"], G["table_row"]
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{p["background"]}" stroke="{s}" stroke-width="{sw}"/>')
        out.append(f'<path d="M{x},{y+th} L{x},{y+4} Q{x},{y} {x+4},{y} L{x+w-4},{y} Q{x+w},{y} {x+w},{y+4} L{x+w},{y+th} Z" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
        out.append(svg_text(cx, y + th / 2, n["label"], fs, tc, "700"))
        for i, row in enumerate(n["rows"]):
            ry = y + th + i * rh
            if i:
                out.append(f'<line x1="{x}" y1="{ry}" x2="{x+w}" y2="{ry}" stroke="{s}" stroke-width="0.5" opacity="0.5"/>')
            out.append(svg_text(x + 8, ry + rh / 2, row, fs - 1, tc, "normal", "start"))
        return "".join(out)
    out.append(svg_text(cx, cy, n["label"], fs, tc))
    return "".join(out)


def svg_edge(e, by_id, p):
    pts = edge_points(e, by_id)
    if not pts:
        return ""
    sw, c = p["stroke_width"], p["edge"]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dash = ' stroke-dasharray="6 4"' if e["style"] == "dashed" else ""
    ms = f' marker-start="url(#m-{e["start"]})"' if e["start"] != "none" else ""
    me = f' marker-end="url(#m-{e["end"]})"' if e["end"] != "none" else ""
    out = [f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"{dash}{ms}{me}/>']
    if e.get("label"):
        segs = list(zip(pts, pts[1:]))
        (x1, y1), (x2, y2) = max(segs, key=lambda s: math.dist(*s))
        lx, ly = (x1 + x2) / 2, (y1 + y2) / 2
        fs = p["font_size"] - 1
        tw = text_width(e["label"], fs) + 8
        nl = str(e["label"]).count("\n") + 1
        th = fs * 1.3 * nl + 4
        if y1 == y2:  # horizontal: label above the line (sequence-friendly)
            ly -= th / 2 + 2
        out.append(f'<rect x="{lx-tw/2:.1f}" y="{ly-th/2:.1f}" width="{tw:.1f}" height="{th:.1f}" fill="{p["label_bg"]}" opacity="0.92"/>')
        out.append(svg_text(lx, ly, e["label"], fs, p["text"]))
    return "".join(out)


def render_svg(spec, p):
    m = G["canvas_margin"]
    nodes = spec["nodes"]
    maxx = max((n["x"] + n["w"] for n in nodes), default=0)
    maxy = max((n["y"] + n["h"] + (p["font_size"] * 2 if n["shape"] == "actor" else 0) for n in nodes), default=0)
    for e in spec.get("edges", []):
        for x, y in e.get("points", []):
            maxx, maxy = max(maxx, x), max(maxy, y)
    top = 0
    title = spec.get("title")
    W, H = maxx + m * 2, maxy + m * 2
    if title:
        top = p["title_size"] * 2
        H += top
    by_id = {n["id"]: n for n in nodes}
    order = sorted(nodes, key=lambda n: 0 if n["shape"] == "group" else 1)
    body = [svg_markers(p["edge"], p["stroke_width"])]
    body.append(f'<rect width="100%" height="100%" fill="{p["background"]}"/>')
    if title:
        body.append(svg_text(m, m + p["title_size"] / 2, title, p["title_size"], p["text"], "700", "start"))
    body.append(f'<g transform="translate({m},{m + top})">')
    body += [svg_node(n, p) for n in order if n["shape"] == "group"]
    body += [svg_node(n, p) for n in order if n["shape"] == "lifeline"]
    body += [svg_edge(e, by_id, p) for e in spec.get("edges", [])]
    body += [svg_node(n, p) for n in order if n["shape"] not in ("group", "lifeline")]
    body.append("</g>")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}" '
            f'font-family="{escape(G["font_family"])}">' + "".join(body) + "</svg>\n")


# ---------------------------------------------------------------- draw.io

def drawio_style(n, p):
    role = p["roles"].get(n["role"], p["roles"]["default"])
    base = (f"whiteSpace=wrap;html=1;fillColor={role['fill']};strokeColor={role['stroke']};fontColor={p['text']};"
            f"fontSize={p['font_size']};fontFamily=Inter;strokeWidth={p['stroke_width']};")
    shp = n["shape"]
    return base + {
        "process": "rounded=0;",
        "rounded": f"rounded=1;arcSize={int(G['radius'] / max(1, min(n['w'], n['h'])) * 100 * 2)};absoluteArcSize=0;",
        "terminator": "rounded=1;arcSize=50;",
        "circle": "ellipse;",
        "decision": "rhombus;",
        "database": "shape=cylinder3;boundedLbl=1;size=10;",
        "document": "shape=document;boundedLbl=1;size=0.15;",
        "cloud": "rounded=1;arcSize=50;dashed=1;dashPattern=2 3;",
        "note": f"shape=note;size=12;fillColor={p['roles']['warning']['fill']};",
        "actor": "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;",
        "group": f"rounded=1;dashed=1;dashPattern=6 4;verticalAlign=top;align=left;spacingLeft=12;fontStyle=1;fontColor={p['muted_text']};container=0;",
        "text": "text;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;",
        "lifeline": f"shape=umlLifeline;perimeter=lifelinePerimeter;size={head_h(n, p['font_size'])};dashed=1;dashPattern=6 4;fontStyle=1;",
        "table": f"swimlane;fontStyle=1;startSize={G['table_header']};horizontal=1;childLayout=stackLayout;collapsible=0;rounded=1;arcSize=4;swimlaneFillColor={p['background']};",
    }[shp]


def render_drawio(spec, p):
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    by_id = {n["id"]: n for n in spec["nodes"]}
    order = sorted(spec["nodes"], key=lambda n: 0 if n["shape"] == "group" else 1)
    ox, oy = 0, 0
    if spec.get("title"):
        oy = p["title_size"] * 2
        cells.append(f'<mxCell id="title" value="{escape(spec["title"], {chr(34): "&quot;"})}" style="text;html=1;fontSize={p["title_size"]};fontStyle=1;fontColor={p["text"]};align=left;" vertex="1" parent="1">'
                     f'<mxGeometry x="0" y="0" width="{max(200, int(text_width(spec["title"], p["title_size"])))}" height="{p["title_size"]*1.6:.0f}" as="geometry"/></mxCell>')

    def val(s):
        return escape(escape(str(s)).replace("\n", "<br>"), {'"': "&quot;"})

    for n in order:
        cid = f"n-{n['id']}"
        cells.append(f'<mxCell id="{cid}" value="{val(n["label"])}" style="{drawio_style(n, p)}" vertex="1" parent="1">'
                     f'<mxGeometry x="{n["x"]+ox}" y="{n["y"]+oy}" width="{n["w"]}" height="{n["h"]}" as="geometry"/></mxCell>')
        if n["shape"] == "table":
            for i, row in enumerate(n["rows"]):
                cells.append(f'<mxCell id="{cid}-r{i}" value="{val(row)}" style="text;html=1;align=left;verticalAlign=middle;spacingLeft=8;fontSize={p["font_size"]-1};fontColor={p["text"]};strokeColor=none;fillColor=none;" vertex="1" parent="{cid}">'
                             f'<mxGeometry y="{G["table_header"] + i*G["table_row"]}" width="{n["w"]}" height="{G["table_row"]}" as="geometry"/></mxCell>')
    for e in spec.get("edges", []):
        st = (f"html=1;rounded=0;endArrow={DRAWIO_MARKER[e['end']]};startArrow={DRAWIO_MARKER[e['start']]};endFill=1;startFill=1;"
              f"strokeColor={p['edge']};strokeWidth={p['stroke_width']};fontSize={p['font_size']-1};fontColor={p['text']};labelBackgroundColor={p['label_bg']};")
        if e["style"] == "dashed":
            st += "dashed=1;dashPattern=6 4;"
        src = f' source="n-{e["from"]}"' if "from" in e and "points" not in e else ""
        tgt = f' target="n-{e["to"]}"' if "to" in e and "points" not in e else ""
        if "points" not in e:
            st += "edgeStyle=orthogonalEdgeStyle;"
        geo = '<mxGeometry relative="1" as="geometry">'
        if "points" in e:
            pts = [(x + ox, y + oy) for x, y in e["points"]]
            geo += f'<mxPoint x="{pts[0][0]}" y="{pts[0][1]}" as="sourcePoint"/><mxPoint x="{pts[-1][0]}" y="{pts[-1][1]}" as="targetPoint"/>'
            if len(pts) > 2:
                geo += '<Array as="points">' + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts[1:-1]) + "</Array>"
        geo += "</mxGeometry>"
        cells.append(f'<mxCell id="{e["id"]}" value="{val(e.get("label", ""))}" style="{st}" edge="1" parent="1"{src}{tgt}>{geo}</mxCell>')
    name = escape(spec.get("title", "Diagram"), {'"': "&quot;"})
    return (f'<mxfile host="lazique-stack"><diagram name="{name}" id="d1">'
            f'<mxGraphModel grid="1" gridSize="{G["grid"]}" background="{p["background"]}"><root>' + "".join(cells) +
            "</root></mxGraphModel></diagram></mxfile>\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", help="output path without extension")
    ap.add_argument("--preset", choices=list(TOKENS["presets"]))
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8"))
    preset_name = a.preset or spec.get("preset", "standard")
    p = TOKENS["presets"][preset_name]
    errors, warnings = normalise(spec)
    if not errors:
        e2, w2 = inspect(spec, p)
        errors += e2
        warnings += w2
    if not errors and not a.check_only:
        out = a.out or os.path.splitext(a.spec)[0]
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        open(out + ".svg", "w", encoding="utf-8").write(render_svg(spec, p))
        open(out + ".drawio", "w", encoding="utf-8").write(render_drawio(spec, p))
        print(f"wrote {out}.svg and {out}.drawio (preset: {preset_name})")
    print(f"inspect: {len(errors)} error(s), {len(warnings)} warning(s)")
    for m in errors:
        print("ERROR  ", m)
    for m in warnings:
        print("WARN   ", m)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
