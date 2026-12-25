"""Step 54: the ship, built from the base's own rockets: starter pack, floor, machines, spares, rounds. Drawing: lib/ship.py, beat 120 (bench: level 3, 2 of 2 reached Vulcanus with nothing lost)."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from ship import *
SPARE = {"gun-turret": (3, 1), "inserter": (6, 1), "medium-electric-pole": (6, 1), "decider-combinator": (4, 1), "solar-panel": (2, 1), "pipe": (10, 1), "crusher": (1, 1)}
drawing = lambda: ship(6, speed=10, beat=120, chunks=6)
surf = lambda g, name="Ship": g.lua(f"for _,p in pairs(F.platforms) do if p.name=='{name}' and p.surface then rcon.print(p.surface.name) end end")
def hub(g, name="Ship"): return g.lua(f"for _,p in pairs(F.platforms) do if p.name=='{name}' and p.hub then local h='' for _,c in pairs(p.hub.get_inventory(1).get_contents()) do h=h..c.name..'='..c.count..' ' end rcon.print((p.space_location and p.space_location.name or 'way')..' '..h..'free '..p.hub.get_inventory(1).count_empty_stacks()..' ghosts '..p.surface.count_entities_filtered{{type={{'entity-ghost','tile-ghost'}}}}..' launched '..F.rockets_launched) end end")
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); os.environ["KEEP"] = "1"
    if not surf(g): g.lua("F.create_space_platform{name='Ship',planet='nauvis',starter_pack='space-platform-starter-pack'}")
    print("up", g.until("(function() for _,p in pairs(F.platforms) do if p.name=='Ship' then return p.surface and p.hub and p.hub.valid end end end)()", 20000, 30, "ship up"), g.clock(), flush=True)
    sf = surf(g); b = drawing(); print("floor", lay(g, sf, *FLOOR)); g.lua(f"game.surfaces['{sf}'].platform.paused=false")
    for k in range(40):
        if noghosts(g, sf, 600): break
        print(g.clock(), hub(g), flush=True)
    print("floor laid", g.clock(), hub(g), flush=True); print(paste_on(g, sf, b))
    for k in range(40):
        if noghosts(g, sf, 600): break
        print(g.clock(), hub(g), flush=True)
    g.run(30); flush(g, sf); tap(g, sf, b, {"piercing-rounds-magazine": (300, 50), **SPARE}); print("built", g.clock(), hub(g), flush=True); g.save("s54")
