"""BENCH: which rocks come near the flanks behind the bow, how big, where. python hits.py AT:LIMIT ... (samples every 0.2 s of game time)"""
import sys, os; from works import *
from collections import Counter
NEAR = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end if not (p and p.hub) then rcon.print("LOST") return end local o={} local hy=p.hub.position.y
for _,a in pairs(p.surface.find_entities_filtered{type="asteroid",area={{-32,hy-12},{31,hy+42}}}) do o[#o+1]=string.format("%s %d %d %d",a.name,a.unit_number or 0,math.floor(a.position.x),math.floor(a.position.y-hy)) end rcon.print(table.concat(o,"\n"))'''
def run(b, st, at, lim, n=130):
    launch(b, st, STOCK, KNOW, 0); lua(b, START % (json.dumps(SPARE), lim, "24,34"), "st")
    for i in range(6): topup(b, STOCK); go(b, "10s")
    topup(b, STOCK); depart(b, at); go(b, "25s"); way = {}
    for i in range(n):
        t = lua(b, NEAR, "near")
        if "LOST" in t: break
        for l in t.splitlines():
            w = l.split()
            if len(w) == 4: way.setdefault((w[0], w[1]), []).append((int(w[2]), int(w[3])))
        go(b, "0.2s")
    c = Counter(); gone = Counter()
    for (k, u), pts in way.items():
        z = k.split("-")[0]; side = "W" if pts[-1][0] < 0 else "E"; c[z, side] += 1
        x, y = pts[-1]
        if y < 38 and -25 <= x <= 25: gone[z, side, y // 8 * 8] += 1
    r = look(b); return f"== {at} limit {lim}: " + (str((round(r[0].get('v', 0)), r[0].get('tiles'))) if r and 'v' in r[0] else "gone") + f"\n   seen beside the hull: {dict(c)}\n   ended beside or in it by rows: " + ", ".join(f"{k} {v}" for k, v in sorted(gone.items())) + "\n   last points of the big ones: " + str([(k[0], v[0], v[-1]) for k, v in way.items() if k[0][:3] in ("big", "hug")][:12])
if __name__ == "__main__":
    jobs = [a.split(":") for a in sys.argv[1:]]; st = S.ship().string()
    with TP(4) as ex:
        for o in ex.map(lambda q: run(q[0], st, float(q[1][0]), int(q[1][1])), zip(("rig", "rig2", "rig3", "rig4"), jobs)): print(o)
