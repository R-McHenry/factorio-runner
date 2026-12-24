"""chart_nomad.py: out/nomad.svg, ore dug by minute with tiles that die and tiles that stay, from out/nomad*.json"""
import json, os
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
S = [("nomad8", "parts for 8 tiles, they move on", "#257de0", ""), ("nomad2", "parts for 2 more tiles, they move on", "#f47230", ""),
     ("nomad_still8", "8 tiles, they stay", "#257de0", "5 4"), ("nomad_still2", "2 more tiles, they stay", "#f47230", "5 4")]
W, H, X0, Y0, END, TOP = 560, 300, 56, 84, 140, 35
X, Y = (lambda t: X0 + min(t, END) / END * W), (lambda v: Y0 + H - v / TOP * H)
s = []
def text(x, y, t, size=12, fill="#666666", a="start", w="normal"):
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" font-weight="{w}">{t}</text>')
text(20, 28, "A mine that takes itself down when its ore is gone, and is built again further on", 17, "#191919", w="600")
text(20, 48, "Thousand iron ore dug, by game minute. Same patch, made thin (60 ore a tile) for the test.", 12)
for v in range(0, TOP + 1, 10):
    s.append(f'<line x1="{X0}" x2="{X0+W}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#e6e6e6"/>'), text(X0 - 8, Y(v) + 4, str(v), 11, a="end")
for t in range(0, END + 1, 20):
    text(X(t), Y0 + H + 18, str(t), 11, a="middle")
for i, (f, name, col, dash) in enumerate(S):
    v = [(r["t"], r["ore"] / 1000) for r in json.load(open(f"{O}/{f}.json"))]
    v = [q for q in v if q[0] <= END]
    v.append((END, v[-1][1]))
    s.append(f'<path fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="{dash}" stroke-linejoin="round" d="M' + " L".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in v) + '"/>')
    text(X(END) + 8, Y(v[-1][1]) + 4 + (8 if f == "nomad_still8" else -4 if f == "nomad2" else 0), name, 12, "#191919")
w, h = X0 + W + 240, Y0 + H + 36
open(f"{O}/nomad.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="system-ui, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>' + "".join(s) + "</svg>")
