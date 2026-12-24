"""A wound in the territory: cells destroyed whole, without ghosts. Do the neighbours lay them again? Free bench: python regrow.py
Uses the save that `python lattice.py 6 b6` leaves."""
import json, os
from g import G
g = G("b6", save="end")
g.lua("game.forces.player.create_ghost_on_entity_death=false rcon.print(1)")
count = lambda: int(g.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name='roboport',force='player'})"))
have = "(function() local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='roboport',force='player'}) do o[#o+1]=math.floor(e.position.x)..','..math.floor(e.position.y) end return o end)()"
before = set(g.j(have))
print("before", len(before))
# a block of 3 by 3 cells about one that has all its neighbours, but not the first (the chests stand there)
pts = {tuple(map(int, p.split(","))) for p in before}
mid = next(p for p in sorted(pts) if all((p[0] + 48 * i, p[1] + 48 * j) in pts and (abs(p[0] + 48 * i - 92) > 20 or abs(p[1] + 48 * j + 38) > 20) for i in (-1, 0, 1) for j in (-1, 0, 1)))
print("wound about", mid, g.lua(f"local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{force='player',area={{{{{mid[0]-70},{mid[1]-70}}},{{{mid[0]+70},{mid[1]+70}}}}}}}) do if e.valid and e.type~='construction-robot' then e.die() n=n+1 end end rcon.print(n)"), "things gone")
hole = before - set(g.j(have))
rows = []
for m in range(50):
    left = len(hole - set(g.j(have)))
    rows.append((m * .5, left))
    print(f"{m*.5:4} min: {left} of the {len(hole)} lost ports still missing, {count()} stand", flush=True)
    if not left:
        break
    g.run(.5)
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "regrow.json"), "w"))
