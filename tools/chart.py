"""chart.py NAME: out/NAME.svg, the growth of a run in small charts, from out/NAME.jsonl and its log (/tmp/NAME.log or out/NAME.log)"""
import json, os, re, shutil, sys
n = sys.argv[1]
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
if os.path.exists(f"/tmp/{n}.log"):
    shutil.copy(f"/tmp/{n}.log", f"{O}/{n}.log")
rows = {round(r["t"], 2): r for r in map(json.loads, open(f"{O}/{n}.jsonl"))}
rows = [rows[k] for k in sorted(rows)]
laid = [(float(a), int(b), c) for a, b, c in re.findall(r"\[ *([\d.]+)m\] THE MERISTEM LAYS (\d+) \d+ (.*?) things", open(f"{O}/{n}.log").read())]
P = [("Mining drills", lambda r: r["n"]["electric-mining-drill"]), ("Stone furnaces", lambda r: r["n"]["stone-furnace"]),
     ("Assemblers", lambda r: r["n"]["assembling-machine-1"]), ("Labs", lambda r: r["n"]["lab"]),
     ("Deployers", lambda r: r["n"]["blueprint-deployer"]), ("Roboports", lambda r: r["n"]["roboport"])]
W, H, X0, Y0, GX, GY = 270, 120, 46, 78, 70, 70
end = max(r["t"] for r in rows)
s = []
def text(x, y, t, size=12, fill="#666666", a="start", w="normal"):
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" font-weight="{w}">{t}</text>')
text(X0 - 26, 28, "A base that lays itself: what stands, by game minute", 17, "#191919", w="600")
text(X0 - 26, 48, "Grey ticks: the meristem lays a page of its tape. Before the first tick the player lays everything by hand.", 12)
step = next(q for q in (20, 30, 60, 120) if end / q <= 6)
for i, (name, f) in enumerate(P):
    x0, y0 = X0 + (i % 3) * (W + GX), Y0 + (i // 3) * (H + GY)
    v = [f(r) for r in rows]
    top = max(v) or 1
    top = next(k * 10 ** e for e in range(5) for k in (1, 2, 4, 5, 10) if k * 10 ** e >= top)
    X, Y = (lambda t: x0 + t / end * W), (lambda q: y0 + H - q / top * H)
    text(x0 - 26, y0 - 12, name, 13, "#191919", w="600")
    for q in (0, top / 2, top):
        s.append(f'<line x1="{x0}" x2="{x0+W}" y1="{Y(q):.1f}" y2="{Y(q):.1f}" stroke="#e6e6e6"/>')
        text(x0 - 6, Y(q) + 4, f"{q:g}", 11, a="end")
    for t in range(0, int(end) + 1, step):
        text(X(t), y0 + H + 16, str(t), 11, a="middle")
    for t, _, _ in laid:
        s.append(f'<line x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{y0+H-7}" y2="{y0+H}" stroke="#9c9c9c"/>')
    s.append(f'<path fill="none" stroke="#257de0" stroke-width="2" stroke-linejoin="round" d="M' + " L".join(f"{X(r['t']):.1f},{Y(q):.1f}" for r, q in zip(rows, v)) + '"/>')
    text(X(rows[-1]["t"]) + 5, Y(v[-1]) + 4, str(v[-1]), 12, "#191919")
w, h = X0 + 3 * W + 2 * GX + 40, Y0 + 2 * H + GY + 36
open(f"{O}/{n}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="system-ui, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>' + "".join(s) + "</svg>")
print(f"{O}/{n}.svg", len(rows), "rows", len(laid), "pages")
