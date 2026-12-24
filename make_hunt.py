"""Stage 11: hunt.plan (from packs_stand): the town makes 202 gun turrets and piercing rounds, the spider sets them in a block on the edge of the small demolisher's land, and a trail of decoys brings it there.
The block's places were read off the bench (map/hunt_guns.json): of a grid of 18 x 16, those with neither lava nor cliff under them."""
import json
from make_silo import *
from make_growth import tour
GUNS = [(int(x), int(y)) for x, y in json.load(open(os.path.join(HERE, "map", "hunt_guns.json")))]      # a turret of 2 x 2 at an even place covers x-1..x, y-1..y
DECOYS = [(-14, -167), (-11, -167), (-14, -164), (-11, -164), (2, -168), (12, -168), (22, -170)]; ROUNDS = 8
g = Draw("g_")
for x, y in GUNS: g.put("g", "gun-turret", x - 1, y - 1, "W")
save(g.layout(), "hunt_block")
q = Draw("y_")
for x, y in DECOYS: q.put("y", "gun-turret", x - 1, y - 1, "W")
save(q.layout(), "hunt_decoys")
AMMO = lambda at_: [f"  carry piercing-rounds-magazine {ROUNDS} in @{x - 1},{y - 1} --name gun-turret on vulcanus" for x, y in at_]
N = len(GUNS) + len(DECOYS)
W_ = {"iron-plate": 200, "copper-plate": 100, "steel-plate": 100, "electronic-circuit": 40, "copper-cable": 80, "plastic-bar": 60, "stone-brick": 20, "iron-gear-wheel": 100, "advanced-circuit": 20, "firearm-magazine": 100}
if __name__ == "__main__":
    plan = ["# Stage 11 (written by make_hunt.py): the small demolisher on the tungsten.", "from packs_stand",
     "research construction-robotics research-speed-3 utility-science-pack modules toolbelt railway explosives electric-energy-accumulators automobilism",
     "carry tungsten-carbide 170 out @147,45 --name steel-chest on vulcanus", "[ at +1m", "  recipe @163,62 foundry casting-iron on vulcanus", "]",
     "[ at +5s"] + vjob("W", "gun-turret", 240, {}, base=W_) + ["]", "[ at +50s"] + vjob("S", "firearm-magazine", 400, {}, base=W_) + ["]", "[ at +100s"] + vjob("E", "piercing-rounds-magazine", 2000, {}, base=W_) + ["]",
     "[ at +4h      # by then the guns and rounds lie in the town's chests", "  save armed", f"  game --file spider.lua trash stone iron-ore copper-ore sulfur", "  at +2m",
      f"  game --file spider.lua requests gun-turret={N} piercing-rounds-magazine={N * ROUNDS}", "  at +10m", "  game --file spider.lua list"] + \
     tour([(146, 24), (102, 14), (102, -42), (74, -40), (62, -84), (62, -108), (52, -150)], 5) + ["  paste out/hunt_block.fkp @0,0 ghosts on vulcanus"] + AMMO(GUNS) + \
     ["  at +12m", "  game --file lua/hunt.lua", "  save block_stands"] + tour([(10, -148)], 5) + ["  paste out/hunt_decoys.fkp @0,0 ghosts on vulcanus"] + AMMO(DECOYS[::-1]) + ["  at +25s"] + \
     tour([(20, -120), (62, -108)], 5) + ["  at +2m", "  game --file lua/hunt.lua", "  save hunted", "  stop", "]", "end 3000m", ""]
    open(os.path.join(HERE, "hunt.plan"), "w").write("\n".join(plan))
