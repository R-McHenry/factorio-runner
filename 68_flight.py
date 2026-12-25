"""Step 68 (189h): the ship flies to Vulcanus with the landing's goods and the spidertron. 68_flight.py GAME [planet]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from ship import *; s54 = importlib.import_module("54_ship")
def fly(g, to, name="Ship", minutes=40):
    sf = s54.surf(g, name); route(g, name, [(to, [SECS(600000)])])
    for k in range(minutes*3):
        g.run(20); r = g.lua(f"local s=game.surfaces['{sf}'] if not s then rcon.print('GONE') return end local p=s.platform if not (p.hub and p.hub.valid) then rcon.print('GONE hub') return end local gt=s.find_entities_filtered{{name='gun-turret'}}[1] rcon.print((p.space_location and p.space_location.name or string.format('%.2f',p.distance or 0))..' speed '..string.format('%.0f',p.speed*60)..' ents '..#s.find_entities_filtered{{force=F}}..' rounds '..p.hub.get_inventory(1).get_item_count('piercing-rounds-magazine')..(gt and ' gun '..math.floor(gt.health)..' kills '..gt.kills or ' NO GUN')..' ghosts '..s.count_entities_filtered{{type='entity-ghost'}})")
        if k % 3 == 0 or r.startswith((to, "GONE")): print(g.clock(), r, flush=True)
        if r.startswith((to, "GONE")): return r
if __name__ == "__main__": g = Game(sys.argv[1]); g.studies = False; print(fly(g, sys.argv[2] if len(sys.argv) > 2 else "vulcanus")); print(s54.hub(g))
