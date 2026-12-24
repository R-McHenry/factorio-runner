"""BENCH: what hits the ship, how big and where. python hits.py AT:LIMIT ... SECS=60"""
import sys, os; from works import *
from collections import Counter
REC = r'''storage.HITS={} script.on_event(defines.events.on_entity_damaged,function(ev) local e=ev.entity if ev.damage_type.name~="impact" or e.force.name~="player" then return end local h=e.surface.platform and e.surface.platform.hub if not h then return end
 local a=e.surface.find_entities_filtered{type="asteroid",position=e.position,radius=9,limit=1}[1] local c=ev.cause or a
 storage.HITS[#storage.HITS+1]=string.format("%s %d %d %d %s %.2f",e.name,math.floor(e.position.x),math.floor(e.position.y-h.position.y),math.floor(ev.original_damage_amount),c and c.valid and c.name or "?",0) end) rcon.print("on")'''
def run(b, st, at, lim, secs):
    lua(b, REC, "rec"); launch(b, st, STOCK, KNOW, 0); lua(b, START % (json.dumps(SPARE), lim, "24,34"), "st")
    for i in range(6): topup(b, STOCK); go(b, "10s")
    topup(b, STOCK); depart(b, at); go(b, f"{secs}s"); r = look(b)
    h = lua(b, 'local n=#storage.HITS for i=1,math.min(n,400) do rcon.print(storage.HITS[i]) end', "hit").splitlines()
    out = [f"== {at} limit {lim}: " + (str((r[0].get('v'), r[0].get('tiles'))) if r else "gone") + f" {len(h)} hits"]; c = Counter()
    for l in h:
        w = l.split()
        if len(w) != 6: continue
        x, y = int(w[1]), int(w[2]); c[w[4], "W" if x < -14 else "E" if x > 12 else "mid", f"y{y // 10 * 10}"] += 1
    out += [f"   {k} {v}" for k, v in c.most_common(14)] + ["   first: " + " ; ".join(h[:12])]; return "\n".join(out)
if __name__ == "__main__":
    jobs = [a.split(":") for a in sys.argv[1:]]; st = S.ship().string()
    with TP(4) as ex:
        for o in ex.map(lambda q: run(q[0], st, float(q[1][0]), int(q[1][1]), 60), zip(("rig", "rig2", "rig3", "rig4"), jobs)): print(o)
