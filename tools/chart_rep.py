"""chart_rep.py: out/replicator.svg, cells by minute for the replicator's designs, from out/replicator*.json"""
import json, os
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
S = [("replicator_norobots", "first design, shared robots", "#9c9c9c", 150), ("replicator", "new design, one copy at a time", "#257de0", 90), ("replicator_fast", "new design, many at a time", "#f47230", 84)]
W, H, X0, Y0, END, TOP = 620, 300, 56, 84, 160, 40
X, Y = (lambda t: X0 + t / END * W), (lambda q: Y0 + H - q / TOP * H)
s = []
def text(x, y, t, size=12, fill="#666666", a="start", w="normal"):
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" font-weight="{w}">{t}</text>')
text(20, 28, "A cell that makes cells: how many stand, by game minute", 17, "#191919", w="600")
text(20, 48, "In the new design every cell brings 50 robots of its own. The plot of ground has room for 36 cells.", 12)
for q in range(0, TOP + 1, 10):
    s.append(f'<line x1="{X0}" x2="{X0+W}" y1="{Y(q):.1f}" y2="{Y(q):.1f}" stroke="#e6e6e6"/>'), text(X0 - 8, Y(q) + 4, str(q), 11, a="end")
for t in range(0, END + 1, 20):
    text(X(t), Y0 + H + 18, str(t), 11, a="middle")
for i, (f, name, col, stop) in enumerate(S):
    v = [r for r in json.load(open(f"{O}/{f}.json")) if r["t"] <= stop + .5]
    s.append(f'<path fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" d="M' + " L".join(f"{X(r['t']):.1f},{Y(r['cells']):.1f}" for r in v) + '"/>')
    y = Y0 + 16 + 20 * i
    s.append(f'<line x1="{X0+14}" x2="{X0+36}" y1="{y-4}" y2="{y-4}" stroke="{col}" stroke-width="3"/>'), text(X0 + 44, y, name, 12, "#191919")
w, h = X0 + W + 30, Y0 + H + 36
open(f"{O}/replicator.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="system-ui, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>' + "".join(s) + "</svg>")
