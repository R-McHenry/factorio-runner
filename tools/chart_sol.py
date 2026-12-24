"""chart_sol.py: out/solar.svg, what the solar field can give and what is drawn from it, from out/solar*.json"""
import json, os
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
q, p = (json.load(open(f"{O}/{f}.json")) for f in ("solar_quick", "solar"))
S = [([(r["t"], r["panels"] * .042) for r in q], "field, sides wait 10 to 55 s", "#257de0"),
     ([(r["t"], r["panels"] * .042) for r in p], "field, sides wait 10 to 230 s", "#00b894"),
     ([(r["t"], r["load"]) for r in q], "drawn, day and night", "#f47230")]
W, H, X0, Y0, END, TOP = 560, 300, 56, 84, 260, 80
X, Y = (lambda t: X0 + t / END * W), (lambda v: Y0 + H - v / TOP * H)
s = []
def text(x, y, t, size=12, fill="#666666", a="start", w="normal"):
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" font-weight="{w}">{t}</text>')
text(20, 28, "A solar field that copies itself when its batteries run low at night", 17, "#191919", w="600")
text(20, 48, "MW by game minute; the field at 42 kW a panel, its mean over day and night. The load was raised by hand at 60 and 150.", 12)
for v in range(0, TOP + 1, 20):
    s.append(f'<line x1="{X0}" x2="{X0+W}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#e6e6e6"/>'), text(X0 - 8, Y(v) + 4, str(v), 11, a="end")
for t in range(0, END + 1, 40):
    text(X(t), Y0 + H + 18, str(t), 11, a="middle")
for v, name, col in S:
    s.append(f'<path fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" d="M' + " L".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in v) + '"/>')
    text(X(v[-1][0]) + 8, Y(v[-1][1]) + 4, name, 12, "#191919")
w, h = X0 + W + 210, Y0 + H + 36
open(f"{O}/solar.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="system-ui, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>' + "".join(s) + "</svg>")
