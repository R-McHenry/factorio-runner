"""Stage 11: hunt.plan (from packs_stand): the town makes 202 gun turrets and piercing rounds, the spider sets them in a block on the edge of the small demolisher's land, and a trail of decoys brings it there.
The block's places were read off the bench (map/hunt_guns.json): of a grid of 18 x 16, those with neither lava nor cliff under them."""
import json
from make_silo import *
from make_growth import tour
GUNS = [(int(x), int(y)) for x, y in json.load(open(os.path.join(HERE, "map", "hunt_guns.json")))] + [(x, y) for x in (70, 72) for y in range(-184, -152, 2)]      # a turret of 2 x 2 at an even place covers x-1..x, y-1..y
DECOYS = [(-14, -167), (-11, -167), (-14, -164), (-11, -164), (2, -168), (12, -168), (22, -170)]; ROUNDS = 8
g = Draw("g_")
for x, y in GUNS: g.put("g", "gun-turret", x, y, "W")
save(g.layout(), "hunt_block")
q = Draw("y_")
for x, y in DECOYS: q.put("y", "gun-turret", x, y, "W")
save(q.layout(), "hunt_decoys")
POLE = ["  paste out/town_poles_b.fkp @0,0 ghosts on vulcanus      # a pole stood in the box the old arm was ordered out of"]
AMMO = lambda at_: [f"  carry piercing-rounds-magazine {ROUNDS} in @{x - 1},{y - 1} --name gun-turret on vulcanus" for x, y in at_]
N = 226      # the game itself refuses some twenty of the places (lava under a corner)
W_ = {"iron-plate": 200, "copper-plate": 100, "steel-plate": 100, "electronic-circuit": 40, "copper-cable": 80, "plastic-bar": 60, "stone-brick": 20, "iron-gear-wheel": 100, "advanced-circuit": 20, "firearm-magazine": 100}
# it walks round its land all day and passes the decoys within the half hour; they wake it, and it goes for whatever shoots
LURE = tour([(10, -148)], 5) + ["  paste out/hunt_decoys.fkp @0,0 ghosts force on vulcanus"] + AMMO(DECOYS[::-1]) + ["  at +25s"] + \
     tour([(20, -120), (62, -108)], 5) + [l for _ in range(6) for l in ("  at +10m", "  game --file lua/hunt.lua")] + ["  save hunted", "  stop", "]", "end 3000m", ""]
if __name__ == "__main__":
    S = {"plastic-bar": 800, "sulfur": 300, "solar-panel": 8, "logistic-robot": 7, "electric-engine-unit": 60}; KEEP = {"space-platform-foundation": 12}
    fourth = ["fourth: game --file lua/route.lua name=raft nauvis:" + ABOARD({**S, **KEEP}) + ",carbon>240,firearm-magazine>1750 vulcanus:quiet>36000",
     "on topups repeat 1m when done fourth do game --file lua/topup.lua x=-70 y=-34 platform=raft " + kv({**S, **KEEP}), vpad("hunt_pad", {**S, "carbon": 260}).strip(),
     "on unloads repeat 1m when done fourth do game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=150 y=21 first=pipe:1 goods=" + ",".join([*S, "carbon"])]
    plan = ["# Stage 11 (written by make_hunt.py): the small demolisher on the tungsten.", "from packs_stand", *fourth,
     "research construction-robotics research-speed-3 utility-science-pack modules toolbelt railway explosives electric-energy-accumulators automobilism research-speed-4 inserter-capacity-bonus-3 electric-energy-distribution-2 laser",
     "carry tungsten-carbide 170 out @147,45 --name steel-chest on vulcanus", "recipe @131,30 foundry casting-iron on vulcanus      # steel lies in heaps; the thirty robots were spending themselves on iron from the camp, sixty tiles off",
     "[ at +5s"] + vjob("W", "gun-turret", 240, {}, base=W_) + POLE + ["]", "[ at +50s"] + vjob("S", "firearm-magazine", 400, {}, base=W_) + POLE + ["]", "[ at +100s"] + vjob("E", "piercing-rounds-magazine", 2000, {}, base=W_) + POLE + ["]",
     "[ at +5h      # by then the guns and rounds lie in the town's chests", "  save armed", f"  game --file spider.lua trash stone iron-ore copper-ore sulfur", "  at +2m",
      f"  game --file spider.lua requests gun-turret={N} piercing-rounds-magazine={N * ROUNDS}", "  at +10m", "  game --file spider.lua list"] + \
     tour([(146, 24), (102, 14), (102, -42), (74, -40), (62, -84), (62, -108), (51, -166)], 5) + ["  paste out/hunt_block.fkp @0,0 ghosts force on vulcanus"] + AMMO(GUNS) + \
     ["  at +12m", "  game --file lua/hunt.lua", "  save block_stands"] + LURE
    open(os.path.join(HERE, "hunt.plan"), "w").write("\n".join(plan))
    i = next(k for k, l in enumerate(plan) if "game --file spider.lua requests gun" in l)
    open(os.path.join(HERE, "hunt2.plan"), "w").write("\n".join(["# hunt.plan's second half, from the save armed: the first try left the spider ten tiles short of the block's back rows.", "from armed", "[ at +80m      # 920 rounds were not enough for them all", "  game --file spider.lua trash stone iron-ore copper-ore sulfur", "  at +2m"] + plan[i:]))
    HOME = [(62, -108), (62, -84), (74, -40), (102, -42), (102, 14), (146, 24)]
    more = [f"  carry piercing-rounds-magazine 6 in @{x - 1},{y - 1} --name gun-turret on vulcanus" for x, y in GUNS]
    open(os.path.join(HERE, "hunt3.plan"), "w").write("\n".join(["# A second load of rounds for the block, then the lure: with five or six in each gun, and none in thirty of them, it was broken.", "from block_stands",
      "on watch repeat 5s when done lured do game --file lua/hunt.lua",
      "[ at +2s"] + tour(HOME, 1) + ["  game --file spider.lua requests gun-turret=30 piercing-rounds-magazine=1400", "  at +8m", "  game --file spider.lua list"] + tour(HOME[::-1][1:] + [(51, -166)], 1) + more + ["  at +12m", "  game --file lua/hunt.lua", "  save block_full"] +
      [l for l in LURE] )
      .replace("  paste out/hunt_decoys", "  lured: paste out/hunt_decoys"))
    # the tungsten itself lies on the next one's land (territory A of lands.lua, x -256..31, y -512..-193): the same block, filled again, and decoys where that land comes nearest to it
    D2 = [(x, y) for y in (-196, -202, -208) for x in (18, 22, 26, 30)]; dd = Draw("z_")
    for x, y in D2: dd.put("z", "gun-turret", x, y, "E")
    save(dd.layout(), "hunt_decoys2")
    full = [f"  carry piercing-rounds-magazine 8 in @{x - 1},{y - 1} --name gun-turret on vulcanus" for x, y in GUNS]
    open(os.path.join(HERE, "hunt4.plan"), "w").write("\n".join(["# The second demolisher, whose land the tungsten is on.", "from hunted", "on watch repeat 10s when done lured do game --file lua/hunt.lua",
      "[ at +2s"] + tour(HOME, 1) + ["  at +60m      # guns and rounds enough", "  game --file spider.lua requests gun-turret=95 piercing-rounds-magazine=1900", "  at +12m", "  game --file spider.lua list"] + tour(HOME[::-1][1:] + [(51, -166)], 1) + ["  paste out/hunt_block.fkp @0,0 ghosts force on vulcanus"] + full + ["  at +14m", "  game --file lua/hunt.lua", "  save block_again"] +
      tour([(40, -186)], 1) + ["  lured: paste out/hunt_decoys2.fkp @0,0 ghosts force on vulcanus"] + AMMO(D2) + ["  at +30s"] + tour([(62, -108)], 1) + [l for _ in range(12) for l in ("  at +10m", "  game --file lua/lands.lua -10 -14 8 0")] + ["  save hunted_two", "  stop", "]", "end 3000m", ""]))
