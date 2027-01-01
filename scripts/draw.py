"""Draws the SVGs used in README.md. Standard library only.

    python scripts/draw.py            # hero + packets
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
    "dark": dict(bg="#191724", rule="#37334d", text="#e0def4", dim="#a5a1bf",
                 mark="#ebbcba", hot="#f6c177", cool="#9ccfd8", cell="#403d52"),
    "light": dict(bg="#ffffff", rule="#dcd7e0", text="#3f3a5c", dim="#6b6685",
                  mark="#b4637a", hot="#a8620a", cool="#286983", cell="#cfc9dc"),
}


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
        W, H, x0, x1, top, pitch, fs = 640, 860, 172, 604, 330, 74, 21
    else:
        W, H, x0, x1, top, pitch, fs = 1200, 640, 48, 1010, 76, 78, 19
    span = (END - START).days
    px = lambda d: x0 + (x1 - x0) * (dt.date.fromisoformat(d) - START).days / span
    py = lambda layer: top + pitch * LAYERS.index(layer)
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="{c["bg"]}"/>']

    # layer rules; on desktop the deep ones stop short, leaving room for the name
    for i, layer in enumerate(LAYERS):
        y = top + pitch * i
        left = x0 if small or i < 3 else 640
        b.append(f'<path d="M{left} {y}H{x1 + (0 if small else 18)}" stroke="{c["rule"]}" stroke-width="1.5"/>')
        if small:
            b.append(text(36, y + 7, layer, fs, c["dim"]))
        else:
            b.append(text(x1 + 34, y + 6, layer, fs, c["dim"]))

    # the descent
    pts = [(px(d), py(l)) for _, d, l, _ in PROJECTS]
    d = f"M{n(pts[0][0])} {n(pts[0][1])}" + "".join(f"H{n(x)}V{n(y)}" for x, y in pts[1:])
    b.append(f'<path d="{d}" fill="none" stroke="{c["mark"]}" stroke-width="3" stroke-linejoin="round"/>')
    b.append(f'<path class="run" pathLength="1000" d="{d}" fill="none" stroke="{c["text"]}" stroke-width="5" '
             f'stroke-linecap="round" stroke-dasharray="14 2000" stroke-dashoffset="14"/>')

    for (name, _, _, side), (x, y) in zip(PROJECTS, pts):
        building = name == "orbit"
        b.append(f'<rect x="{n(x - 7)}" y="{n(y - 7)}" width="14" height="14" '
                 f'fill="{c["bg"] if building else c["mark"]}" stroke="{c["mark"]}" stroke-width="3"/>')
        if building:
            b.append(f'<rect class="blink" x="{n(x - 3)}" y="{n(y - 3)}" width="6" height="6" fill="{c["hot"]}"/>')
        label = name + (", in progress" if building and not small else "")
        lx, anchor = (x + 17, "start") if side == "right" else (x - 17, "end")
        b.append(text(lx, y - 13, label, fs + (1 if small else 2), c["text"], 700, anchor))

    if small:
        b.append(text(34, 128, "Ashwin Rai", 95, c["text"], 800))
        b.append(text(38, 184, "I keep ending up", 25, c["dim"]))
        b.append(text(38, 218, "one layer lower.", 25, c["dim"]))
    else:
        b.append(text(42, 418, "Ashwin", 138, c["text"], 800))
        b.append(text(42, 544, "Rai", 138, c["text"], 800))
        b.append(text(318, 508, "I keep ending up", 23, c["dim"]))
        b.append(text(318, 540, "one layer lower.", 23, c["dim"]))

    base = top + pitch * 6 + (52 if small else 62)
    for year in (2025, 2026, 2027):
        x = px(f"{year}-01-01")
        b.append(text(x, base, str(year), fs, c["dim"], anchor="middle"))
    css = ("@keyframes r{0%{stroke-dashoffset:14}70%,100%{stroke-dashoffset:-1000}}"
           "@keyframes k{50%{opacity:0}}.run{animation:r 11s linear infinite}.blink{animation:k 1.1s steps(1) infinite}")
    title = ("Ashwin Rai. Projects plotted by first commit and by distance from the browser: "
             + ", ".join(f"{p[0]} ({p[2]})" for p in PROJECTS) + ".")
    return svg(W, H, title, b, css)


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
