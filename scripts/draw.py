"""Draws the SVGs used in README.md. Standard library only.

    python scripts/draw.py            # everything except the hours chart
    python scripts/hours.py           # commit-hours chart (also run weekly by CI)

Text is drawn as outlines because GitHub serves README images in a context
where web fonts do not load. Colours are Rose Pine, as in my alacritty.toml,
with Rose Pine Dawn inks for GitHub's light theme.
"""
import datetime as dt
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONT = json.loads((ROOT / "scripts" / "glyphs.json").read_text())
ADV = FONT["advance"] / FONT["upem"]

THEMES = {
    "dark": dict(bg="#191724", panel="#211e30", rule="#37334d", text="#e0def4", dim="#a5a1bf", cell="#403d52",
                 love="#eb6f92", gold="#f6c177", rose="#ebbcba", pine="#4aa3c7", foam="#9ccfd8", iris="#c4a7e7"),
    "light": dict(bg="#ffffff", panel="#f6f4f9", rule="#dcd7e0", text="#3f3a5c", dim="#6b6685", cell="#cfc9dc",
                  love="#b4375f", gold="#a8620a", rose="#b85c50", pine="#1f6a8c", foam="#1f7f88", iris="#7a55a6"),
}
for _t in THEMES.values():
    _t.update(mark=_t["rose"], hot=_t["gold"])

# every project keeps one colour across the hero, the skills map and its diagram
HUE = {"UniBLOGic": "love", "Chess Royale": "pine", "DevZEN": "iris", "Rivon": "foam", "NexusHR": "rose",
       "Restroworks": "rose", "kairo": "pine", "orbit": "gold", "Linux, from Go": "text", "Weecom": "dim"}


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def width(s, size):
    return len(s) * ADV * size


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    """One string as a single <path>, baseline at y."""
    if anchor == "end":
        x -= width(s, size)
    elif anchor == "middle":
        x -= width(s, size) / 2
    k = size / FONT["upem"]
    glyphs, d = FONT["weights"][str(weight)], []
    for i, ch in enumerate(s):
        if ch == " ":
            continue
        ox = x + i * ADV * size
        for op, *c in glyphs[ch]:
            pts = [n(ox + v * k) if j % 2 == 0 else n(y - v * k) for j, v in enumerate(c)]
            d.append(op + " ".join(pts))
    return f'<path fill="{fill}" d="{"".join(d)}"{extra}/>'


def svg(w, h, title, body, css=""):
    style = f"<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>" if css else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t"><title id="t">{title}</title>{style}{"".join(body)}</svg>\n')


def save(name, s):
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text(s)


# ── hero ─────────────────────────────────────────────────────────────────────

LAYERS = ["app", "websocket", "container", "memory", "disk", "daemon", "syscall"]

# name, first commit, layer, where its label sits relative to the point
PROJECTS = [
    ("UniBLOGic", "2024-10-16", "app", "right"),
    ("Chess Royale", "2024-12-31", "websocket", "right"),
    ("DevZEN", "2025-02-15", "container", "right"),
    ("Rivon", "2025-12-17", "memory", "left"),
    ("NexusHR", "2026-01-18", "app", "right"),
    ("kairo", "2026-06-06", "disk", "left"),
    ("orbit", "2026-11-11", "daemon", "left"),
    ("Linux, from Go", "2026-12-30", "syscall", "left"),
]
START, END = dt.date(2024, 10, 1), dt.date(2027, 1, 10)


def hero(theme, small=False):
    c = THEMES[theme]
    if small:
        W, H, x0, x1, top, pitch, fs = 640, 900, 172, 604, 372, 74, 21
    else:
        W, H, x0, x1, top, pitch, fs = 1200, 664, 48, 1010, 84, 80, 19
    span = (END - START).days
    px = lambda d: x0 + (x1 - x0) * (dt.date.fromisoformat(d) - START).days / span
    py = lambda layer: top + pitch * LAYERS.index(layer)
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>']
    pts = [(px(d), py(l)) for _, d, l, _ in PROJECTS]
    ends = [x for x, _ in pts[1:]] + [x1]

    # what each project dug out: a tinted column from the surface to its layer
    for (name, *_), (x, y), e in zip(PROJECTS, pts, ends):
        if y > top:
            b.append(f'<rect x="{n(x)}" y="{top}" width="{n(e - x)}" height="{n(y - top)}" '
                     f'fill="{c[HUE[name]]}" opacity=".13"/>')
    for i, layer in enumerate(LAYERS):
        y = top + pitch * i
        left = x0 if small or i < 3 else 640
        b.append(f'<path d="M{left} {y}H{x1 + (0 if small else 18)}" stroke="{c["rule"]}" stroke-width="1.5"/>')
        b.append(text(36, y + 7, layer, fs, c["dim"]) if small else text(x1 + 34, y + 6, layer, fs, c["dim"]))

    for (name, *_), (x, y), e, nxt in zip(PROJECTS, pts, ends, [p[1] for p in pts[1:]] + [pts[-1][1]]):
        b.append(f'<path d="M{n(x)} {n(y)}H{n(e)}V{n(nxt)}" fill="none" stroke="{c[HUE[name]]}" '
                 f'stroke-width="4" stroke-linejoin="round"/>')
    d = f"M{n(pts[0][0])} {n(pts[0][1])}" + "".join(f"H{n(x)}V{n(y)}" for x, y in pts[1:])
    b.append(f'<path class="run" pathLength="1000" d="{d}" fill="none" stroke="{c["text"]}" stroke-width="5" '
             f'stroke-linecap="round" stroke-dasharray="14 2000" stroke-dashoffset="14"/>')

    for (name, _, _, side), (x, y) in zip(PROJECTS, pts):
        building, hue = name == "orbit", c[HUE[name]]
        b.append(f'<rect x="{n(x - 8)}" y="{n(y - 8)}" width="16" height="16" '
                 f'fill="{c["bg"] if building else hue}" stroke="{hue}" stroke-width="3"/>')
        if building:
            b.append(f'<rect class="blink" x="{n(x - 4)}" y="{n(y - 4)}" width="8" height="8" fill="{hue}"/>')
        label = name + (", in progress" if building and not small else "")
        lx, anchor = (x + 18, "start") if side == "right" else (x - 18, "end")
        b.append(text(lx, y - 14, label, fs + (1 if small else 2), c["text"], 700, anchor))

    if small:
        b.append(text(34, 128, "Ashwin Rai", 95, c["text"], 800))
        b.append(text(38, 180, "Software engineer at Restroworks", 24, c["rose"], 700))
        b.append(text(38, 222, "I keep ending up one layer lower.", 24, c["dim"]))
    else:
        b.append(text(42, 430, "Ashwin", 138, c["text"], 800))
        b.append(text(42, 556, "Rai", 138, c["text"], 800))
        b.append(text(312, 482, "Software engineer", 23, c["rose"], 700))
        b.append(text(312, 510, "at Restroworks", 23, c["rose"], 700))
        b.append(text(312, 536, "I keep ending up", 18.5, c["dim"]))
        b.append(text(312, 558, "one layer lower.", 18.5, c["dim"]))

    base = top + pitch * 6 + (52 if small else 64)
    for year in (2025, 2026, 2027):
        b.append(text(px(f"{year}-01-01"), base, str(year), fs, c["dim"], anchor="middle"))
    css = ("@keyframes r{0%{stroke-dashoffset:14}70%,100%{stroke-dashoffset:-1000}}"
           "@keyframes k{50%{opacity:0}}.run{animation:r 11s linear infinite}.blink{animation:k 1.1s steps(1) infinite}")
    title = ("Ashwin Rai, software engineer at Restroworks. Projects plotted by first commit and by distance from the browser: "
             + ", ".join(f"{p[0]} ({p[2]})" for p in PROJECTS) + ".")
    return svg(W, H, title, b, css)


# ── skills map ───────────────────────────────────────────────────────────────

COLS = ["Restroworks", "Weecom", "Rivon", "DevZEN", "UniBLOGic", "Chess Royale", "orbit", "kairo"]
R, W_, V, D, U, C, O, K = range(8)
SKILLS = [
    ("Languages", [("Go", [V, O, K]), ("TypeScript", [R, V, D, U, C]), ("Python", [W_])]),
    ("Services", [("Express", [R, V, D, U, C]), ("Chi", [V, O]), ("Django REST", [W_]), ("gRPC", [K]),
                  ("WebSockets", [V, D, C])]),
    ("Data", [("PostgreSQL", [V, D, U, C]), ("MongoDB", [R]), ("Redis", [R, V, D, C]), ("SQS", [R, U])]),
    ("Cloud", [("Docker", [R, V, D, U, C, O]), ("Kubernetes", [D]), ("AWS S3", [R, D, U, C]),
               ("AWS ECS", [R, U]), ("AWS Lambda", [R])]),
    ("Interface", [("React", [R, V, D, U, C]), ("Next.js", [V, D, C])]),
    ("Systems", [("Write-ahead log", [K]), ("mDNS, sockets", [O])]),
]


def skills(theme, small=False):
    c = THEMES[theme]
    if small:
        W, x0, x1, top, row, lx, fs, box = 640, 232, 614, 186, 40, 28, 21, 26
    else:
        W, x0, x1, top, row, lx, fs, box = 1200, 356, 1176, 84, 36, 176, 19, 24
    step, total, gap = (x1 - x0) / len(COLS), sum(len(r) for _, r in SKILLS), 50 if small else 14
    H = top + total * row + len(SKILLS) * gap + (10 if small else 12)
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>']
    for i, name in enumerate(COLS):
        x, hue = x0 + step * (i + .5), c[HUE[name]]
        if small:
            b.append(f'<g transform="translate({n(x + 7)} {top - 12})rotate(-90)">{text(0, 0, name, 21, hue, 700)}</g>')
        else:
            words = name.split()
            for j, w in enumerate(words):
                b.append(text(x, top - 22 - 20 * (len(words) - 1 - j), w, 15.5, hue, 700, "middle"))
        b.append(f'<path d="M{n(x)} {top - 4}V{H - 16}" stroke="{hue}" stroke-width="1.5" opacity=".28"/>')
    y = top
    for group, rows in SKILLS:
        if small:
            b.append(text(lx, y + 36, group.upper(), 18, c["dim"], 700))
            y += gap
        else:
            b.append(f'<path d="M24 {y}H{x1}" stroke="{c["rule"]}" stroke-width="1.5"/>')
            b.append(text(24, y + gap / 2 + 24, group, fs, c["dim"]))
            y += gap / 2
        for name, used in rows:
            mid = y + row / 2
            b.append(text(lx, mid + 7, name, fs, c["text"], 700))
            xs = [x0 + step * (i + .5) for i in used]
            if len(xs) > 1:
                b.append(f'<path d="M{n(xs[0])} {mid}H{n(xs[-1])}" stroke="{c["cell"]}" stroke-width="3"/>')
            for i, x in zip(used, xs):
                b.append(f'<rect x="{n(x - box / 2)}" y="{n(mid - box / 2)}" width="{box}" height="{box}" rx="4" '
                         f'fill="{c[HUE[COLS[i]]]}"/>')
            y += row
        if not small:
            y += gap / 2
    title = "Skills and where I used them. " + " ".join(
        f"{s}: {', '.join(COLS[i] for i in u)}." for _, rows in SKILLS for s, u in rows)
    return svg(W, H, title, b)


# ── project diagrams ─────────────────────────────────────────────────────────
# Each picture draws into a 568 x 232 box inside a small linked tile.

def box(c, x, y, w, h, label="", hue=None, fill=None, size=19):
    s = (f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="5" fill="{fill or c["panel"]}" '
         f'stroke="{hue or c["cell"]}" stroke-width="2.5"/>')
    return s + (text(x + w / 2, y + h / 2 + 7, label, size, c["text"], 700, "middle") if label else "")


def wire(d, hue):
    return f'<path class="flow" d="{d}" fill="none" stroke="{hue}" stroke-width="3" stroke-dasharray="7 7"/>'


def pic_orbit(c, hue):
    b = [f'<circle class="ping" cx="284" cy="116" r="{r}" fill="none" stroke="{hue}" stroke-width="2" opacity="{o}" '
         f'style="animation-delay:{i * .5}s"/>' for i, (r, o) in enumerate([(78, .6), (112, .35)])]
    for x, y in ((8, 6), (430, 6), (8, 176), (430, 176)):
        b.append(wire(f"M284 116L{x + 65} {y + 25}", hue))
        b.append(box(c, x, y, 130, 50, "worker"))
    return b + [box(c, 204, 84, 160, 64, "master", hue)]


def pic_rivon(c, hue):
    b = [text(262, 20, "bids", 19, c["foam"], 700, "end"), text(306, 20, "asks", 19, c["love"], 700)]
    for i, (l, r) in enumerate([(92, 120), (150, 96), (128, 184), (206, 158), (248, 236)]):
        y = 38 + i * 39
        b.append(f'<rect class="lv" x="{262 - l}" y="{y}" width="{l}" height="29" rx="3" fill="{c["foam"]}" '
                 f'style="transform-origin:262px 0;animation-delay:-{i * .7:.1f}s"/>')
        b.append(f'<rect class="lv" x="306" y="{y}" width="{r}" height="29" rx="3" fill="{c["love"]}" '
                 f'style="transform-origin:306px 0;animation-delay:-{i * .9 + .4:.1f}s"/>')
    return b + [f'<path d="M284 6V226" stroke="{c["cell"]}" stroke-width="2.5"/>']


def pic_devzen(c, hue):
    b = [box(c, 2, 8, 268, 216, hue=hue), f'<path d="M2 42H270M92 42V224M92 150H270" stroke="{c["cell"]}" stroke-width="2"/>']
    b += [f'<circle cx="{20 + i * 18}" cy="25" r="5" fill="{c["cell"]}"/>' for i in range(3)]
    b += [f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="4" fill="{c[h]}"/>' for x, y, w, h in (
        (14, 60, 56, "cell"), (24, 82, 46, "cell"), (24, 104, 52, "iris"), (14, 126, 40, "cell"),
        (108, 60, 70, "love"), (124, 82, 104, "foam"), (124, 104, 76, "gold"), (108, 126, 30, "cell"))]
    b += [text(106, 184, "$ bash", 19, c["text"], 700),
          f'<rect class="blink" x="182" y="168" width="11" height="20" fill="{hue}"/>',
          wire("M270 184H356", hue), text(313, 166, "ws", 19, c["dim"], 400, "middle")]
    b += [box(c, 356, 8, 210, 216), text(372, 38, "pod", 19, c["dim"]),
          box(c, 374, 54, 174, 52, "unzip S3", size=18), box(c, 374, 158, 174, 52, "PTY", hue),
          wire("M461 106V158", hue)]
    return b


def pic_nexushr(c, hue):
    b = []
    for i in range(3):
        x, y = 2 + i * 13, 34 + i * 16
        b.append(box(c, x, y, 104, 132))
    b += [f'<rect x="44" y="{86 + i * 20}" width="{w}" height="8" rx="4" fill="{c["cell"]}"/>' for i, w in enumerate((64, 48, 70, 36))]
    b += [wire("M134 130H186", hue), box(c, 186, 90, 122, 80, "", hue),
          text(247, 125, "TF-IDF ×", 18, c["text"], 700, "middle"), text(247, 150, "meaning", 18, c["text"], 700, "middle"),
          wire("M308 130H352", hue)]
    for i, w in enumerate((198, 162, 128, 84, 46)):
        b.append(f'<rect class="lv" x="362" y="{14 + i * 43}" width="{w}" height="30" rx="3" fill="{hue if i < 2 else c["cell"]}" '
                 f'style="transform-origin:362px 0;animation-delay:-{i * .6:.1f}s"/>')
    return b


def pic_uniblogic(c, hue):
    b = [box(c, 2, 88, 92, 56, "S3"), wire("M94 116H130", hue), box(c, 130, 88, 92, 56, "SQS"),
         wire("M222 116H258", hue), box(c, 258, 76, 112, 80, "FFmpeg", hue)]
    y = 2
    for label, w, h in (("1080p", 124, 70), ("720p", 98, 55), ("480p", 82, 46), ("360p", 72, 40)):
        b.append(wire(f"M370 116H398V{n(y + h / 2)}H426", hue))
        b.append(box(c, 426, y, w, h, label, size=18))
        y += h + 6
    return b


def pic_kairo(c, hue):
    b = [box(c, 2, 80, 112, 64, "producer"), wire("M114 112H156", hue),
         box(c, 156, 50, 256, 124), text(284, 38, "log on disk", 19, c["dim"], 400, "middle")]
    for i in range(5):
        b.append(f'<rect x="{170 + i * 46}" y="66" width="38" height="66" rx="3" fill="{hue}" opacity="{.35 + i * .16:.2f}"/>')
        b.append(text(189 + i * 46, 158, "crc", 15, c["dim"], 400, "middle"))
    return b + [wire("M412 112H454", hue), box(c, 454, 80, 112, 64, "consumer", hue)]


TILES = {
    "orbit": (pic_orbit, "in progress: discovery and pairing work"),
    "Rivon": (pic_rivon, "300K+ orders load-tested, p99 33 ms"),
    "DevZEN": (pic_devzen, "one pod and one zip per project"),
    "NexusHR": (pic_nexushr, "~1,000 candidates ranked in 2026"),
    "UniBLOGic": (pic_uniblogic, "one upload in, four sizes out"),
    "kairo": (pic_kairo, "on disk first, delivered second"),
}
TILE_CSS = ("@keyframes w{to{stroke-dashoffset:-28}}@keyframes k{50%{opacity:0}}@keyframes l{50%{transform:scaleX(.82)}}"
            "@keyframes g{50%{opacity:.1}}.flow{animation:w 1.4s linear infinite}.blink{animation:k 1.1s steps(1) infinite}"
            ".lv{animation:l 5s ease-in-out infinite}.ping{animation:g 3s ease-in-out infinite}")


def tile(theme, name):
    """Two fit side by side on desktop; on a phone each one fills the width."""
    c, (pic, fact) = THEMES[theme], TILES[name]
    hue, W, H = c[HUE[name]], 600, 352
    b = [f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{c["bg"]}" stroke="{c["rule"]}" stroke-width="2"/>',
         text(34, 52, name, 32, hue, 800), text(34, 84, fact, 21, c["dim"]),
         f'<g transform="translate(36 112)scale(.93)">{"".join(pic(c, hue))}</g>']
    return svg(W, H, f"{name}: {fact}.", b, TILE_CSS).replace('width="600" height="352" role', 'width="412" height="242" role', 1)


# ── career timeline ──────────────────────────────────────────────────────────

JOBS = [("IIIT Bhagalpur", "B.Tech, computer science", "2022-11-01", "2026-07-15", "iris"),
        ("Weecom", "backend intern", "2024-06-01", "2024-09-30", "foam"),
        ("Restroworks", "software engineer", "2026-01-01", None, "rose")]


def career(theme, small=False):
    c = THEMES[theme]
    W, x0, x1, top, row, fs = (640, 32, 608, 30, 92, 22) if small else (1200, 250, 1164, 34, 58, 19)
    first, last = dt.date(2022, 10, 1), dt.date(2027, 2, 1)
    px = lambda d: x0 + (x1 - x0) * (d - first).days / (last - first).days
    H = top + row * 3 + 52
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>']
    for yr in range(2023, 2028):
        x = px(dt.date(yr, 1, 1))
        b.append(f'<path d="M{n(x)} {top - 8}V{H - 46}" stroke="{c["rule"]}" stroke-width="1.5"/>')
        b.append(text(x, H - 20, str(yr), fs - 1, c["dim"], 400, "middle"))
    for i, (place, role, start, end, h) in enumerate(JOBS):
        y, hue = top + row * i, c[h]
        xa = px(dt.date.fromisoformat(start))
        xb = px(dt.date.fromisoformat(end)) if end else px(dt.date(2027, 1, 20))
        if small:
            b.append(f'<rect x="{x0}" y="{y}" width="{n(width(place + "  " + role, fs) + 6)}" height="32" fill="{c["bg"]}"/>')
            b.append(text(x0, y + 24, place, fs, hue, 700))
            b.append(text(x0 + width(place + "  ", fs), y + 24, role, fs, c["dim"]))
            by, bh = y + 42, 26
        else:
            b.append(text(36, y + 29, place, fs + 1, hue, 700))
            by, bh = y + 4, 38
        b.append(f'<rect x="{n(xa)}" y="{by}" width="{n(xb - xa)}" height="{bh}" rx="5" fill="{hue}" opacity="{1 if end is None else .8}"/>')
        if not small:
            inside = xb - xa > width(role, fs) + 30
            rx, anchor, col = (xa + 16, "start", c["bg"]) if inside else ((xb + 14, "start", c["dim"]) if end else (xa - 14, "end", c["dim"]))
            b.append(text(rx, y + 30, role, fs, col, 700 if inside else 400, anchor))
        if end is None:
            b.append(f'<path class="blink" d="M{n(xb + 7)} {by}V{by + bh}" stroke="{hue}" stroke-width="5"/>')
    return svg(W, H, "Career: " + "; ".join(f"{p}, {r}, {a[:4]} to {e[:4] if e else 'now'}" for p, r, a, e, _ in JOBS) + ".",
               b, "@keyframes k{50%{opacity:0}}.blink{animation:k 1.1s steps(1) infinite}")


# ── learning track ───────────────────────────────────────────────────────────

TRACK = ["process", "timeouts", "pipes", "/proc", "namespaces", "cgroups", "container", "orbit"]


def track(theme, small=False):
    c = THEMES[theme]
    hues = ["foam", "foam", "pine", "pine", "iris", "iris", "love", "gold"]
    if small:
        W, H, fs = 640, 306, 22
        pts = [(84 + i * 157, 84) for i in range(4)] + [(84 + i * 157, 216) for i in (3, 2, 1, 0)]
    else:
        W, H, fs = 1200, 168, 19
        pts = [(86 + i * 147, 72) for i in range(8)]
    d = "M" + "L".join(f"{x} {y}" for x, y in pts)
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>',
         f'<path d="{d}" fill="none" stroke="{c["cell"]}" stroke-width="4"/>',
         f'<path class="flow" d="{d}" fill="none" stroke="{c["text"]}" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 26"/>']
    for i, ((x, y), name, h) in enumerate(zip(pts, TRACK, hues)):
        end = name == "orbit"
        b.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{c[h] if end else c["bg"]}" stroke="{c[h]}" stroke-width="4"/>')
        b.append(text(x, y + 7, str(i + 1), 20, c["bg"] if end else c[h], 700, "middle"))
        if small and i == 3:  # the track turns down here, so clear it behind the label
            b.append(f'<rect x="{x - 40}" y="{y + 34}" width="80" height="32" fill="{c["bg"]}"/>')
        b.append(text(x, y + 56, name, fs, c["text"], 700, "middle"))
    return svg(W, H, "Learning plan, in order: " + ", ".join(TRACK) + ".", b,
               "@keyframes w{to{stroke-dashoffset:-56}}.flow{animation:w 2.4s linear infinite}")


# ── away from the code ───────────────────────────────────────────────────────

def away_chess(c):
    s, b = 34, []
    for r in range(5):
        for q in range(9):
            if (r + q) % 2:
                b.append(f'<rect x="{q * s}" y="{r * s}" width="{s}" height="{s}" fill="{c["cell"]}" opacity=".7"/>')
    hops = [(0, 4), (1, 2), (3, 3), (4, 1), (6, 2), (8, 1)]  # every step is a legal knight move
    at = [(q * s + s / 2, r * s + s / 2) for q, r in hops]
    b.append('<path d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in at) + f'" fill="none" stroke="{c["pine"]}" stroke-width="3" class="flow" stroke-dasharray="7 7"/>')
    b += [f'<circle cx="{n(x)}" cy="{n(y)}" r="{11 if i == 5 else 6}" fill="{c["pine"]}"/>' for i, (x, y) in enumerate(at)]
    return b


def away_football(c):
    line = f'fill="none" stroke="{c["cell"]}" stroke-width="3"'
    b = [f'<rect x="2" y="2" width="302" height="166" {line}/>', f'<path d="M153 2V168" {line}/>', f'<circle cx="153" cy="85" r="30" {line}/>',
         f'<path d="M2 38H46V132H2M304 38H260V132H304" {line}/>']
    runs = [(34, 120), (96, 42), (150, 110), (212, 50), (246, 100), (300, 84)]
    b.append('<path d="M' + "L".join(f"{x} {y}" for x, y in runs) + f'" fill="none" stroke="{c["foam"]}" stroke-width="3" class="flow" stroke-dasharray="7 7"/>')
    return b + [f'<circle cx="{x}" cy="{y}" r="{9 if i < 5 else 7}" fill="{c["foam"] if i < 5 else c["text"]}"/>' for i, (x, y) in enumerate(runs)]


def away_retry(c):
    b = []
    for i in range(18):
        x, y, won = (i % 6) * 52, (i // 6) * 58, i == 17
        b.append(f'<rect x="{x + 2}" y="{y + 2}" width="42" height="46" rx="5" fill="{c["gold"] if won else "none"}" '
                 f'stroke="{c["gold"] if won else c["cell"]}" stroke-width="3"{" class=" + chr(34) + "blink" + chr(34) if won else ""}/>')
        if not won:
            b.append(f'<path d="M{x + 15} {y + 17}l16 16m0-16l-16 16" stroke="{c["love"]}" stroke-width="3" stroke-linecap="round"/>')
    return b


AWAY = [("Chess", "turned into Chess Royale", "pine", away_chess),
        ("Football", "gave Rivon its market", "foam", away_football),
        ("Black Myth: Wukong", "retrying without backoff", "gold", away_retry)]


def away(theme, small=False):
    c = THEMES[theme]
    W, H = (640, 606) if small else (1200, 306)
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>']
    for i, (name, line, h, pic) in enumerate(AWAY):
        if small:
            x, y = 32, 34 + i * 190
            b.append(f'<g transform="translate({x} {y})scale(.88)">{"".join(pic(c))}</g>')
            b += [text(324, y + 64, name, 25, c[h], 700), text(324, y + 98, line, 20.5, c["dim"])]
        else:
            x = 36 + i * 394
            b.append(f'<g transform="translate({x} 32)">{"".join(pic(c))}</g>')
            b += [text(x, 246, name, 22, c[h], 700), text(x, 276, line, 19, c["dim"])]
    return svg(W, H, " ".join(f"{a} {l}." for a, l, *_ in AWAY), b,
               "@keyframes w{to{stroke-dashoffset:-28}}@keyframes k{50%{opacity:.45}}"
               ".flow{animation:w 1.4s linear infinite}.blink{animation:k 1.6s ease-in-out infinite}")


# ── the eighteen-packet bug ──────────────────────────────────────────────────

def packets(theme, small=False):
    c = THEMES[theme]
    cols, rows = (9, 2) if small else (18, 1)
    W, H = (640, 372) if small else (1200, 232)
    fs = 22 if small else 19
    x0, y0, cell, gap = 36, 78, 46 if small else 47, 8
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>',
         text(x0, 46, "one shared UDP socket" if small else "one shared UDP socket, 9,216-byte send buffer", fs, c["text"], 700)]
    css = ["@keyframes f{0%,2%{opacity:.45}5%,100%{opacity:1}}"]
    for i in range(18):
        x, y = x0 + (i % cols) * (cell + gap), y0 + (i // cols) * (cell + gap)
        b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{c["cell"]}" '
                 f'style="animation:f 9s {n(i * .22)}s linear infinite both"/>')
        b.append(text(x + cell / 2, y + cell / 2 + 6, str(i + 1), 17, c["text"], 400, "middle"))
    right = x0 + cols * (cell + gap) - gap
    bottom = y0 + rows * (cell + gap) - gap
    b.append(f'<path d="M{x0 - 10} {y0 - 10}V{bottom + 10}H{right + 10}V{y0 - 10}" fill="none" '
             f'stroke="{c["dim"]}" stroke-width="2"/>')
    ex = right + 28
    ey = bottom - cell
    b.append(f'<rect x="{ex}" y="{ey}" width="{78 if not small else 76}" height="{cell}" rx="3" fill="none" stroke="{c["mark"]}" stroke-width="3"/>')
    b.append(text(ex + 39, ey + cell / 2 + 7, "en0", fs, c["mark"], 700, "middle"))
    if small:
        for i, s in enumerate(["9,216 bytes ÷ 512 per packet = 18",
                               "16 of 17 interfaces never transmit,", "so nothing drains. en0, the one that",
                               "works, waits behind them for good."]):
            b.append(text(x0, bottom + 54 + i * 32, s, fs, c["hot"] if i == 0 else c["dim"]))
    else:
        b.append(text(x0, bottom + 50, "9,216 ÷ 512 = 18", fs, c["hot"], 700))
        b.append(text(x0 + 232, bottom + 50, "16 of 17 interfaces never transmit, so nothing drains.", fs, c["dim"]))
        b.append(text(x0 + 232, bottom + 78, "en0, the one that works, waits behind them for good.", fs, c["dim"]))
    return svg(W, H, "A send buffer with room for 18 packets, all stuck, and the working interface en0 blocked behind it.",
               b, "".join(css))


# ── commit hours ─────────────────────────────────────────────────────────────

LATE = {23, 0, 1, 2, 3}


def hours(theme, counts, small=False):
    c = THEMES[theme]
    W, H, fs = (640, 330, 22) if small else (1200, 270, 19)
    x0, x1, base, high = 36, W - 36, H - 62, 120 if small else 110
    total, late = sum(counts), sum(counts[h] for h in LATE)
    # the day starts at noon, so the late hours sit together instead of wrapping
    order = [(h + 12) % 24 for h in range(24)]
    step = (x1 - x0) / 24
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>',
         text(x0, 46, f"{total:,} public commits by hour, IST", fs, c["text"], 700)]
    note = f"{late / total:.0%} land between 11pm and 4am"
    b.append(text(x0, 78, note, fs, c["mark"]) if small else text(x1, 46, note, fs, c["mark"], 400, "end"))
    for i, h in enumerate(order):
        v = counts[h]
        bh = max(high * v / max(counts), 2)
        b.append(f'<rect x="{n(x0 + i * step)}" y="{n(base - bh)}" width="{n(step - (4 if small else 8))}" '
                 f'height="{n(bh)}" fill="{c["mark"] if h in LATE else c["cell"]}"/>')
    for h, s in ((12, "noon"), (18, "6pm"), (0, "midnight"), (6, "6am")):
        b.append(text(x0 + order.index(h) * step, base + 34, s, fs, c["dim"]))
    return svg(W, H, f"{total:,} public commits by hour of day. {note}.", b)


def variants(name, fn, *args):
    for theme in THEMES:
        save(f"{name}-{theme}.svg", fn(theme, *args))
        save(f"{name}-{theme}-sm.svg", fn(theme, *args, small=True))


if __name__ == "__main__":
    variants("hero", hero)
    variants("packets", packets)
    variants("skills", skills)
    variants("career", career)
    variants("track", track)
    variants("away", away)
    for _name in TILES:
        for _theme in THEMES:
            save(f"{_name.lower()}-{_theme}.svg", tile(_theme, _name))
