# MIT License
#
# Copyright (c) 2026 Nikhil Sunder
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
"""Generate the toros-dev cube artwork from one isometric projection.

Run from anywhere; the site root defaults to this file's parent directory:

    python tools/gen_cube.py

Writes three files:

    _includes/cube-figure.svg   27 cubelets, classed by vintage, period and concept
    _includes/cube-mark.svg     the three visible faces, for the header and footer
    favicon.svg                 the mark with fixed colours and a dark-scheme rule

The figure's classes are the contract with assets/main.scss: a cubelet is
``.cl.v{0-2}.p{0-2}.c{0-2}`` and the stylesheet moves and recolours cubelets by
those classes. ``v2`` is the latest vintage, the orange face. One cubelet is
``S`` user units; the stylesheet's translate() offsets assume ``S = 40``.
"""
import math
import sys
from pathlib import Path

SITE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
if not (SITE / "_includes").is_dir():
    raise SystemExit(f"{SITE} is not the site root: no _includes directory")
COS30 = math.cos(math.radians(30))
N = 3


def project(x: float, y: float, z: float, s: float) -> tuple[float, float]:
    """Isometric projection, viewer at (+, +, +). x: vintage, y: period, z: concept."""
    return ((x - y) * COS30 * s, (x + y) * 0.5 * s - z * s)


def pts(corners, s: float) -> str:
    return " ".join(f"{px:.2f},{py:.2f}" for px, py in (project(*c, s) for c in corners))


def top(x, y, z):
    return [(x, y, z + 1), (x + 1, y, z + 1), (x + 1, y + 1, z + 1), (x, y + 1, z + 1)]


def right(x, y, z):  # the +x face: period across, concept down
    return [(x + 1, y, z), (x + 1, y + 1, z), (x + 1, y + 1, z + 1), (x + 1, y, z + 1)]


def left(x, y, z):  # the +y face: vintage across, concept down
    return [(x, y + 1, z), (x + 1, y + 1, z), (x + 1, y + 1, z + 1), (x, y + 1, z + 1)]


# --- Hero figure -------------------------------------------------------------
S = 40.0
cubelets = []
# Painter's order: each of x, y, z ascending is back to front for this viewer.
for x in range(N):
    for y in range(N):
        for z in range(N):
            v, p, c = x, N - 1 - y, N - 1 - z
            cubelets.append(
                f'  <g class="cl v{v} p{p} c{c}">'
                f'<polygon class="f-top" points="{pts(top(x, y, z), S)}"/>'
                f'<polygon class="f-left" points="{pts(left(x, y, z), S)}"/>'
                f'<polygon class="f-right" points="{pts(right(x, y, z), S)}"/>'
                f"</g>"
            )

# Outline of the latest-vintage layer, shown when as_of() removes it.
x0, x1 = N - 1, N
hexagon = [(x1, N, 0), (x1, 0, 0), (x1, 0, N), (x0, 0, N), (x0, N, N), (x0, N, 0)]
inner = (x1, N, N)
spokes = [(x1, N, 0), (x1, 0, N), (x0, N, N)]
ix, iy = project(*inner, S)
ghost = [f'    <polygon points="{pts(hexagon, S)}"/>']
for sp in spokes:
    sx, sy = project(*sp, S)
    ghost.append(f'    <line x1="{ix:.2f}" y1="{iy:.2f}" x2="{sx:.2f}" y2="{sy:.2f}"/>')


def edge_label(a, b, text, offset, flip=False):
    """Text centred on the edge a-b, rotated to run along it, pushed out by offset."""
    ax, ay = project(*a, S)
    bx, by = project(*b, S)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    ang = math.degrees(math.atan2(by - ay, bx - ax))
    nx, ny = -(by - ay), (bx - ax)
    ln = math.hypot(nx, ny)
    sign = -1 if flip else 1
    mx += sign * nx / ln * offset
    my += sign * ny / ln * offset
    return (
        f'  <text class="axis" x="{mx:.2f}" y="{my:.2f}" text-anchor="middle" '
        f'transform="rotate({ang:.1f} {mx:.2f} {my:.2f})">{text}</text>'
    )


labels = [
    # Upper-left edge of the top face runs along y: later periods toward the apex.
    edge_label((0, N, N), (0, 0, N), "period", 9, flip=True),
    # Upper-right edge runs along x: later vintages toward the viewer.
    edge_label((0, 0, N), (N, 0, N), "vintage", 9, flip=True),
    # Far-left vertical edge runs along z.
    edge_label((0, N, 0), (0, N, N), "concept", 9, flip=True),
]

w_half = N * COS30 * S
vb = (-w_half - 30, -N * S - 30, 2 * w_half + 30 + 52, 2 * N * S + 30 + 32)
figure = "\n".join(
    [
        f'<svg class="cube-figure" viewBox="{vb[0]:.0f} {vb[1]:.0f} {vb[2]:.0f} {vb[3]:.0f}" '
        'role="img" aria-labelledby="cube-figure-title" xmlns="http://www.w3.org/2000/svg">',
        '  <title id="cube-figure-title">A three by three by three cube of reported facts. '
        "Its axes are concept, period and vintage; the facing side is the latest vintage.</title>",
        *labels,
        *cubelets,
        '  <g class="cube-ghost" aria-hidden="true">',
        *ghost,
        "  </g>",
        "</svg>",
        "",
    ]
)
(SITE / "_includes" / "cube-figure.svg").write_text(figure, encoding="utf-8")


# --- Mark --------------------------------------------------------------------
def mark(s: float, classes: bool) -> tuple[str, tuple[float, float, float, float]]:
    out = []
    for i in range(N):
        for j in range(N):
            out.append(("f-top", pts(top(i, j, N - 1), s)))
    for i in range(N):
        for k in range(N):
            out.append(("f-left", pts(left(i, N - 1, k), s)))
    for j in range(N):
        for k in range(N):
            out.append(("f-right", pts(right(N - 1, j, k), s)))
    pad = s * 0.12
    wh = N * COS30 * s
    box = (-wh - pad, -N * s - pad, 2 * wh + 2 * pad, 2 * N * s + 2 * pad)
    body = "".join(f'<polygon class="{c}" points="{p}"/>' for c, p in out)
    return body, box


body, box = mark(10.0, True)
(SITE / "_includes" / "cube-mark.svg").write_text(
    f'<svg class="cube-mark" viewBox="{box[0]:.2f} {box[1]:.2f} {box[2]:.2f} {box[3]:.2f}" '
    f'aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">{body}</svg>\n',
    encoding="utf-8",
)

# Favicon: square canvas, fixed brand colours, lighter navy on dark browser chrome.
side = max(box[2], box[3])
fx = box[0] - (side - box[2]) / 2
fy = box[1] - (side - box[3]) / 2
(SITE / "favicon.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{fx:.2f} {fy:.2f} {side:.2f} {side:.2f}">'
    "<title>toros-dev</title><style>"
    "polygon{stroke-width:1;stroke-linejoin:round}"
    ".f-top{fill:#263c5e;stroke:#3e547a}.f-left{fill:#1b2c49;stroke:#3e547a}"
    ".f-right{fill:#e4572e;stroke:#f4a88e}"
    "@media (prefers-color-scheme:dark){.f-top{fill:#4a659a;stroke:#7d95c2}"
    ".f-left{fill:#35507f;stroke:#7d95c2}}"
    f"</style>{body}</svg>\n",
    encoding="utf-8",
)
print("cube artwork written:", vb, box)
