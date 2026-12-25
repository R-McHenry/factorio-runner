"""chart_worlds.py: out/worlds.svg, one tissue genome on four maps: machines and cells by minute, from out/tissue.json and out/tis*.json"""
import json, os
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
S = [("tissue", "standard map", "#257de0"), ("tis3", "seed 3", "#f47230"), ("tis7", "seed 7", "#00b894"), ("tis11", "seed 11", "#6b6b6b")]
W, H, Y0, END = 330, 260, 96, 105
s = []
def text(x, y, t, size=12, fill="#666666", a="start", w="normal"):
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" font-weight="{w}">{t}</text>')
text(20, 28, "One genome of 20 thousand characters on four maps", 17, "#191919", w="600")
text(20, 48, "By game minute. Each starts from one cell, one mall and a few chests; what a plot becomes, its brains decide from the stock.", 12)
R = {f: json.load(open(f"{O}/{f}.json")) for f, *_ in S}
PAN = [("drills, furnaces, assemblers, labs", 700, 100, lambda r: sum(r[k] for k in ("electric-mining-drill", "stone-furnace", "assembling-machine-1", "lab"))), ("cells", 80, 20, lambda r: r["roboport"] - 1)]
for p, (title, TOP, step, f) in enumerate(PAN):
    X0 = 50 + p * (W + 60)
    X, Y = (lambda t: X0 + t / END * W), (lambda v: Y0 + H - v / TOP * H)
    text(X0, Y0 - 14, title, 13, "#191919", w="600")
    for v in range(0, TOP + 1, step):
        s.append(f'<line x1="{X0}" x2="{X0+W}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#e6e6e6"/>'), text(X0 - 8, Y(v) + 4, str(v), 11, a="end")
    for t in range(0, 101, 20):
        text(X(t), Y0 + H + 18, str(t), 11, a="middle")
    for q, name, col in S:
        v = [(r["t"], f(r)) for r in R[q] if r["t"] <= END]
        s.append(f'<path fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" d="M' + " L".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in v) + '"/>')
for i, (q, name, col) in enumerate(S):
    x = 50 + i * 130
    s.append(f'<line x1="{x}" x2="{x+22}" y1="{Y0+H+44}" y2="{Y0+H+44}" stroke="{col}" stroke-width="3"/>'), text(x + 30, Y0 + H + 48, name, 12, "#191919")
w, h = 50 + 2 * W + 60 + 30, Y0 + H + 66
open(f"{O}/worlds.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="system-ui, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>' + "".join(s) + "</svg>")
