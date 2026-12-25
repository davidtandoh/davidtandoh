#!/usr/bin/env python3
"""Rebuild keel-demo.gif. Needs rsvg-convert, ffmpeg and the Menlo font (macOS).

The fleet shown is illustrative; no real host is queried.
Usage: python3 assets/keel-demo.py
"""
import pathlib
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from html import escape

OUT = pathlib.Path(__file__).with_name("keel-demo.gif")
W, H, FPS = 1280, 806, 20
SIZE, CW, LH, X0, Y0 = 26, 15.653, 37, 44, 106
CREAM, MUTED, DIM = "#fbf8f0", "#b3ad9f", "#8a8478"
AMBER, GREEN, BLUE = "#e9b36a", "#8fc48a", "#7ea2ff"
KEY = "#ff00ff"  # painted in the corners, then made transparent in the GIF
SPIN = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"

INSTALL = "brew install davidtandoh/tap/keel"
HOSTS = [("Mac mini", "GREEN", 38), ("MacBook Pro", "YELLOW", 74), ("Linux box", "GREEN", 22)]
WORKERS = [  # host, agent, task, starting seconds, state
    ("Mac mini", "Claude Code", "fix checkout retries", 754, "working"),
    ("MacBook Pro", "Codex", "review API schema", 341, "working"),
    ("Linux box", "Antigravity", "run eval suite", 1268, "working"),
    ("MacBook Pro", "Cursor", "polish settings page", 97, "needs you"),
]


def text(col, row, s, fill=CREAM, bold=False):
    weight = ' font-weight="700"' if bold else ""
    return (f'<text xml:space="preserve" x="{X0 + col * CW:.1f}" y="{Y0 + row * LH}"'
            f' fill="{fill}"{weight}>{escape(s)}</text>')


def prompt(row, typed, cursor):
    out = text(0, row, "❯", AMBER, True) + text(2, row, typed)
    if cursor:
        x = X0 + (2 + len(typed)) * CW + 2
        out += f'<rect x="{x:.1f}" y="{Y0 + row * LH - 23}" width="14" height="30" fill="{AMBER}"/>'
    return out


def bar(col, row, pct, fill):
    x, y, w = X0 + col * CW, Y0 + row * LH - 15, 220
    return (f'<rect x="{x:.1f}" y="{y}" width="{w}" height="12" rx="6" fill="#33312a"/>'
            f'<rect x="{x:.1f}" y="{y}" width="{max(12, w * pct / 100):.1f}" height="12" rx="6" fill="{fill}"/>')


def draw(f, t):
    """Frame f of the story. t holds the start frame of each beat."""
    out = []
    blink = f // 10 % 2 == 0

    def typed(row, cmd, start, done):
        if f < start:
            return
        n = min(len(cmd), max(0, f - start - 6))
        if f < done:
            out.append(prompt(row, cmd[:n], n < len(cmd) and n > 0 or blink))
        else:
            out.append(prompt(row, cmd, False))

    typed(0, INSTALL, 0, t["brew"])
    if f >= t["brew"]:
        out += [text(0, 1, "==>", BLUE, True), text(4, 1, "Fetching davidtandoh/tap/keel")]
        p = min(1, (f - t["brew"]) / 16)
        out += [bar(38, 1, 100 * p, BLUE), text(54, 1, f"{100 * p:3.0f}%", MUTED)]
    if f >= t["brew"] + 20:
        out += [text(0, 2, "==>", BLUE, True), text(4, 2, "Installed keel", CREAM)]

    typed(4, "keel status", t["status"], t["hosts"])
    if f >= t["hosts"]:
        out += [text(c, 5, s, DIM) for c, s in ((0, "HOST"), (17, "GOVERNOR"), (31, "MEMORY"))]
        for i, (host, state, mem) in enumerate(HOSTS):
            age = f - t["hosts"] - 4 - i * 4
            if age < 0:
                continue
            c = GREEN if state == "GREEN" else AMBER
            now = mem * (1 - (1 - min(1, age / 12)) ** 3)
            out += [text(0, 6 + i, host), text(17, 6 + i, "●", c), text(19, 6 + i, state, c),
                    bar(31, 6 + i, now, c), text(47, 6 + i, f"{now:2.0f}%", MUTED)]

    typed(10, "keel workers", t["workers"], t["agents"])
    if f >= t["agents"]:
        out += [text(0, 11, "4 workers across 3 hosts:", MUTED), text(26, 11, "3 working,", MUTED),
                text(37, 11, "1 needs you", AMBER)]
        out += [text(c, 12, s, DIM)
                for c, s in ((0, "HOST"), (14, "AGENT"), (28, "TASK"), (51, "STATE"), (65, "ELAPSED"))]
        for i, (host, agent, task, secs, state) in enumerate(WORKERS):
            if f < t["agents"] + 4 + i * 4:
                continue
            row, clock = 13 + i, secs + (f - t["agents"]) // FPS
            busy = state == "working"
            c = GREEN if busy else AMBER
            if not busy:
                out.append(f'<rect x="{X0 - 14}" y="{Y0 + row * LH - 27}" width="{W - 2 * X0 + 28}"'
                           f' height="{LH}" rx="8" fill="{AMBER}" fill-opacity=".12"/>')
            mark = SPIN[(f // 2 + i * 3) % len(SPIN)] if busy else "●"
            out += [text(0, row, host, MUTED), text(14, row, agent, CREAM, True), text(28, row, task, MUTED),
                    text(51, row, mark, c), text(53, row, state, c),
                    text(67, row, f"{clock // 60:02d}:{clock % 60:02d}", MUTED)]
    if f >= t["idle"]:
        out.append(prompt(18, "", blink))

    dots = "".join(f'<circle cx="{34 + i * 28}" cy="29" r="8" fill="{c}"/>'
                   for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">'
            f'<rect width="{W}" height="{H}" fill="{KEY}"/>'
            f'<rect width="{W}" height="{H}" rx="20" fill="#121110" shape-rendering="crispEdges"/>'
            f'<path d="M0 58V20A20 20 0 0 1 20 0H{W - 20}A20 20 0 0 1 {W} 20V58Z" fill="#1e1d19"'
            f' shape-rendering="crispEdges"/>{dots}'
            f'<text x="{W / 2}" y="37" text-anchor="middle" font-family="Menlo" font-size="20" fill="{DIM}">keel</text>'
            f'<g font-family="Menlo" font-size="{SIZE}">{"".join(out)}</g></svg>')


def timeline():
    t = {"brew": 6 + len(INSTALL) + 6}
    t["status"] = t["brew"] + 32
    t["hosts"] = t["status"] + 6 + len("keel status") + 5
    t["workers"] = t["hosts"] + 40
    t["agents"] = t["workers"] + 6 + len("keel workers") + 5
    t["idle"] = t["agents"] + 24
    return t


def make_corners_transparent(path):
    """Mark the KEY colour transparent in the first frame; later frames never repaint it."""
    data = bytearray(path.read_bytes())
    size = 2 << (data[10] & 7)
    table = data[13:13 + 3 * size]

    def distance(i):
        r, g, b = table[3 * i:3 * i + 3]
        return (255 - r) + g + (255 - b)

    index = min(range(size), key=distance)
    assert distance(index) < 24, "corner colour missing from palette"
    gce = data.index(b"\x21\xf9\x04", 13 + 3 * size)
    data[gce + 3] |= 1
    data[gce + 6] = index
    path.write_bytes(data)


def main():
    t = timeline()
    total = t["idle"] + 100
    # Open on the finished fleet view, so viewers with autoplay off still see it.
    order = list(range(total - 40, total)) + list(range(total - 40))
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)

        def render(job):
            n, f = job
            subprocess.run(["rsvg-convert", "-o", tmp / f"{n:04d}.png"], input=draw(f, t).encode(), check=True)

        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(render, enumerate(order)))
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", tmp / "%04d.png", "-filter_complex",
             "split[a][b];[a]palettegen=max_colors=128:reserve_transparent=1:stats_mode=full[p];"
             "[b][p]paletteuse=dither=none:diff_mode=rectangle", "-loop", "0", OUT], check=True)
    make_corners_transparent(OUT)
    print(f"{OUT.name}: {len(order)} frames, {len(order) / FPS:.1f}s, {OUT.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
