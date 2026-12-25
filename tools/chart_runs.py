"""chart_runs.py: out/runs.svg, roboports by minute for the one-piece runs m8 to m15, from the logs in out/"""
import os, re
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
S = [("m8", "#c4c4c4"), ("m9", "#9c9c9c"), ("m10", "#6b6b6b"), ("m11", "#00b894"), ("m14", "#f47230"), ("m15", "#257de0")]
R = {}
for n, _ in S:
    f = f"{O}/{n}.log"
    if os.path.exists(f):
        R[n] = [(float(m[1]), int(m[2])) for m in (re.match(r"\[ *([\d.]+)m\] know .*?roboport(\d+)", l) for l in open(f)) if m]
END = max(400, max(v[-1][0] for v in R.values()))
TOP = max(50, max(max(q for _, q in v) for v in R.values()))
END, TOP = -(-END // 50) * 50, -(-TOP // 10) * 10
W, H, X0, Y0 = 640, 320, 56, 96
X, Y = (lambda t: X0 + t / END * W), (lambda v: Y0 + H - v / TOP * H)
s = []
def text(x, y, t, size=12, fill="#666666", a="start", w="normal"):
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" font-weight="{w}">{t}</text>')
text(20, 28, "Roboports in the main run, by game minute", 17, "#191919", w="600")
text(20, 48, "Every line is one run in one piece from the starting kit; each tape mends what stopped the one before.", 12)
text(20, 66, "By hand: two fast arms in m10 at 380, a chest opened in m11 at 455. Not drawn: m12 (as m11, 41 at 455), m13 (cut short).", 12)
for v in range(0, int(TOP) + 1, 10):
    s.append(f'<line x1="{X0}" x2="{X0+W}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#e6e6e6"/>'), text(X0 - 8, Y(v) + 4, str(v), 11, a="end")
for t in range(0, int(END) + 1, 100):
    text(X(t), Y0 + H + 18, str(t), 11, a="middle")
for i, (n, col) in enumerate(q for q in S if q[0] in R):
    s.append(f'<path fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" d="M' + " L".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in R[n]) + '"/>')
    y = Y0 + 14 + 19 * i
    s.append(f'<line x1="{X0+14}" x2="{X0+36}" y1="{y-4}" y2="{y-4}" stroke="{col}" stroke-width="3"/>'), text(X0 + 44, y, f"{n}: {R[n][-1][1]} at {R[n][-1][0]:.0f}", 12, "#191919")
w, h = X0 + W + 30, Y0 + H + 36
open(f"{O}/runs.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="system-ui, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>' + "".join(s) + "</svg>")
