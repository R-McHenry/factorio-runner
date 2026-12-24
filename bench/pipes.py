"""BENCH: which pipes of the drawing do not hold their fluid in the ship that stands on a bench. python pipes.py BENCH"""
import sys; from works import *
h = S.ship(); NAME = dict(water="water", copper="molten-copper", iron="molten-iron", ox0="thruster-oxidizer", ox="thruster-oxidizer", fuel0="thruster-fuel", fuel="thruster-fuel", hot="fluoroketone-hot", cold="fluoroketone-cold")
t = lua(sys.argv[1], r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="ship" then p=q end end local s=p.surface local hy=p.hub.position.y
for _,e in pairs(s.find_entities_filtered{name={"pipe","pipe-to-ground"}}) do local f="-" for k,v in pairs(e.get_fluid_contents()) do f=k end rcon.print(math.floor(e.position.x).." "..math.floor(e.position.y-hy).." "..f) end''', "pp")
has = {(int(a), int(b)): c for a, b, c in (l.split() for l in t.splitlines())}
from collections import defaultdict
bad = defaultdict(list); good = defaultdict(int)
for c, f in h.net.items():
    if has.get(c) == NAME[f]: good[f] += 1
    else: bad[f].append((c, has.get(c)))
for f in sorted(set(h.net.values())): print(f, "right", good[f], "wrong", len(bad[f]), sorted(bad[f], key=lambda z: z[0][1])[:14])
