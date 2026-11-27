"""Path geometry helpers for the authoring generator.

- parse(d): SVG path data -> list of absolute segments
- fmt(segs): absolute segments -> compact path data
- transform(d, fn, mirror): apply a similarity transform (keeps arcs as arcs)
- classify(nodes): decide which nodes are solid bodies, cut details or plain lines
  for the duotone and filled variants (uses cairo for hit testing)
"""
import math
import re

TOKEN = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?")
ARGS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}


def _num(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def parse(d):
    """Absolute segments: ('M',x,y) ('L',x,y) ('C',x1,y1,x2,y2,x,y) ('Q',x1,y1,x,y)
    ('A',rx,ry,rot,large,sweep,x,y) ('Z',). H/V/S/T are expanded."""
    toks = TOKEN.findall(d)
    i = 0
    out = []
    cx = cy = sx = sy = 0.0
    last_c = last_q = None
    cmd = None
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd in "Zz":
                out.append(("Z",))
                cx, cy = sx, sy
                last_c = last_q = None
                continue
        n = ARGS[cmd.upper()]
        vals = [float(v) for v in toks[i:i + n]]
        i += n
        rel = cmd.islower()
        C = cmd.upper()
        ox, oy = (cx, cy) if rel else (0.0, 0.0)
        if C == "M":
            cx, cy = vals[0] + ox, vals[1] + oy
            sx, sy = cx, cy
            out.append(("M", cx, cy))
            cmd = "l" if rel else "L"
            last_c = last_q = None
        elif C == "L":
            cx, cy = vals[0] + ox, vals[1] + oy
            out.append(("L", cx, cy))
            last_c = last_q = None
        elif C == "H":
            cx = vals[0] + (cx if rel else 0)
            out.append(("L", cx, cy))
            last_c = last_q = None
        elif C == "V":
            cy = vals[0] + (cy if rel else 0)
            out.append(("L", cx, cy))
            last_c = last_q = None
        elif C == "C":
            x1, y1, x2, y2, x, y = vals
            seg = ("C", x1 + ox, y1 + oy, x2 + ox, y2 + oy, x + ox, y + oy)
            out.append(seg)
            last_c = (seg[3], seg[4])
            last_q = None
            cx, cy = seg[5], seg[6]
        elif C == "S":
            x2, y2, x, y = vals
            x1, y1 = (2 * cx - last_c[0], 2 * cy - last_c[1]) if last_c else (cx, cy)
            seg = ("C", x1, y1, x2 + ox, y2 + oy, x + ox, y + oy)
            out.append(seg)
            last_c = (seg[3], seg[4])
            last_q = None
            cx, cy = seg[5], seg[6]
        elif C == "Q":
            x1, y1, x, y = vals
            seg = ("Q", x1 + ox, y1 + oy, x + ox, y + oy)
            out.append(seg)
            last_q = (seg[1], seg[2])
            last_c = None
            cx, cy = seg[3], seg[4]
        elif C == "T":
            x, y = vals
            x1, y1 = (2 * cx - last_q[0], 2 * cy - last_q[1]) if last_q else (cx, cy)
            seg = ("Q", x1, y1, x + ox, y + oy)
            out.append(seg)
            last_q = (x1, y1)
            last_c = None
            cx, cy = seg[3], seg[4]
        elif C == "A":
            rx, ry, rot, large, sweep, x, y = vals
            seg = ("A", rx, ry, rot, int(large), int(sweep), x + ox, y + oy)
            out.append(seg)
            cx, cy = seg[6], seg[7]
            last_c = last_q = None
    return out


def fmt(segs):
    s = ""
    for g in segs:
        c = g[0]
        if c == "Z":
            s += "Z"
        elif c == "A":
            s += f"A{_num(g[1])} {_num(g[2])} {_num(g[3])} {g[4]} {g[5]} {_num(g[6])} {_num(g[7])}"
        else:
            s += c + " ".join(_num(v) for v in g[1:])
    return s


def transform(d, fn, mirror=False, scale=1.0, rotate=0.0):
    """fn maps (x, y) -> (x, y). For arcs: radii scale by `scale`, rotation adds
    `rotate`, sweep flips when `mirror`."""
    out = []
    for g in parse(d):
        c = g[0]
        if c == "Z":
            out.append(g)
        elif c == "A":
            x, y = fn(g[6], g[7])
            sweep = 1 - g[5] if mirror else g[5]
            out.append(("A", g[1] * scale, g[2] * scale, g[3] + rotate, g[4], sweep, x, y))
        else:
            pts = g[1:]
            new = []
            for k in range(0, len(pts), 2):
                new.extend(fn(pts[k], pts[k + 1]))
            out.append((c, *new))
    return fmt(out)


# ---------- cairo-backed hit testing ----------

def _arc_center(x1, y1, rx, ry, phi, fa, fs, x2, y2):
    """SVG spec F.6.5 endpoint -> centre parameterisation."""
    phi = math.radians(phi)
    cp, sp = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    x1p = cp * dx + sp * dy
    y1p = -sp * dx + cp * dy
    rx, ry = abs(rx), abs(ry)
    lam = (x1p ** 2) / (rx ** 2) + (y1p ** 2) / (ry ** 2)
    if lam > 1:
        s = math.sqrt(lam)
        rx, ry = rx * s, ry * s
    num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p
    den = rx * rx * y1p * y1p + ry * ry * x1p * x1p
    co = math.sqrt(max(0.0, num / den)) if den else 0.0
    if fa == fs:
        co = -co
    cxp = co * rx * y1p / ry
    cyp = -co * ry * x1p / rx
    cx = cp * cxp - sp * cyp + (x1 + x2) / 2
    cy = sp * cxp + cp * cyp + (y1 + y2) / 2

    def ang(ux, uy, vx, vy):
        a = math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
        return a

    t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    if not fs and dt > 0:
        dt -= 2 * math.pi
    elif fs and dt < 0:
        dt += 2 * math.pi
    return cx, cy, rx, ry, phi, t1, dt


def to_cairo(ctx, d):
    ctx.new_path()
    cx = cy = 0.0
    for g in parse(d):
        c = g[0]
        if c == "M":
            ctx.move_to(g[1], g[2]); cx, cy = g[1], g[2]
        elif c == "L":
            ctx.line_to(g[1], g[2]); cx, cy = g[1], g[2]
        elif c == "C":
            ctx.curve_to(*g[1:]); cx, cy = g[5], g[6]
        elif c == "Q":
            x1, y1, x, y = g[1:]
            ctx.curve_to(cx + 2 / 3 * (x1 - cx), cy + 2 / 3 * (y1 - cy), x + 2 / 3 * (x1 - x), y + 2 / 3 * (y1 - y), x, y)
            cx, cy = x, y
        elif c == "A":
            rx, ry, rot, fa, fs, x, y = g[1:]
            if rx == 0 or ry == 0 or (abs(x - cx) < 1e-9 and abs(y - cy) < 1e-9):
                ctx.line_to(x, y)
            else:
                ccx, ccy, rrx, rry, phi, t1, dt = _arc_center(cx, cy, rx, ry, rot, fa, fs, x, y)
                ctx.save()
                ctx.translate(ccx, ccy)
                ctx.rotate(phi)
                ctx.scale(rrx, rry)
                if dt > 0:
                    ctx.arc(0, 0, 1, t1, t1 + dt)
                else:
                    ctx.arc_negative(0, 0, 1, t1, t1 + dt)
                ctx.restore()
            cx, cy = x, y
        elif c == "Z":
            ctx.close_path()


def _ctx():
    import cairocffi as cairo
    surf = cairo.ImageSurface(cairo.FORMAT_A8, 4, 4)
    return cairo.Context(surf)


def samples(d, step=0.25):
    ctx = _ctx()
    to_cairo(ctx, d)
    flat = ctx.copy_path_flat()
    pts = []
    cur = None
    start = None
    for kind, p in flat:
        if kind == 0:  # move
            cur = p; start = p; pts.append(p)
        elif kind in (1,):  # line
            L = math.hypot(p[0] - cur[0], p[1] - cur[1])
            n = max(1, int(L / step))
            for k in range(1, n + 1):
                pts.append((cur[0] + (p[0] - cur[0]) * k / n, cur[1] + (p[1] - cur[1]) * k / n))
            cur = p
        elif kind == 3 and start is not None:  # close
            p = start
            L = math.hypot(p[0] - cur[0], p[1] - cur[1])
            n = max(1, int(L / step))
            for k in range(1, n + 1):
                pts.append((cur[0] + (p[0] - cur[0]) * k / n, cur[1] + (p[1] - cur[1]) * k / n))
            cur = p
    return pts


def is_closed(d):
    segs = parse(d)
    if not segs:
        return False
    if any(g[0] == "Z" for g in segs):
        return True
    # circles drawn as two arcs return to their start point
    sx, sy = segs[0][1], segs[0][2]
    last = segs[-1]
    ex, ey = last[-2], last[-1]
    moved = len(segs) > 1
    return moved and math.hypot(ex - sx, ey - sy) < 1e-3 and area(d) > 1


def area(d):
    ctx = _ctx()
    to_cairo(ctx, d)
    x1, y1, x2, y2 = ctx.fill_extents()
    return (x2 - x1) * (y2 - y1)


def inside_share(inner, outer, tol=0.45):
    """Share of `inner`'s outline that lies inside (or within tol of) `outer`'s fill."""
    ctx = _ctx()
    to_cairo(ctx, outer)
    ctx.set_line_width(2 * tol)
    pts = samples(inner)
    if not pts:
        return 0.0
    hit = sum(1 for (x, y) in pts if ctx.in_fill(x, y) or ctx.in_stroke(x, y))
    return hit / len(pts)


def classify(ds, overrides=None):
    """Roles per node index: 'solid', 'cut' or 'line'."""
    overrides = overrides or {}
    roles = [None] * len(ds)
    for i, r in overrides.items():
        roles[i] = r
    order = sorted(range(len(ds)), key=lambda i: -area(ds[i]) if is_closed(ds[i]) else 0)
    solids = [i for i in range(len(ds)) if roles[i] == "solid"]
    # closed shapes, biggest first
    for i in order:
        if roles[i] is not None or not is_closed(ds[i]):
            continue
        if any(inside_share(ds[i], ds[s]) > 0.85 for s in solids):
            roles[i] = "cut"
        else:
            roles[i] = "solid"
            solids.append(i)
    for i in range(len(ds)):
        if roles[i] is not None:
            continue
        roles[i] = "cut" if any(inside_share(ds[i], ds[s]) > 0.85 for s in solids) else "line"
    return roles
