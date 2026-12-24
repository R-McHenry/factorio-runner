"""Stage 12: metal.plan (from hunted): three big mining drills on the freed tungsten, the spider for a cart, and metallurgic science in the town."""
from make_hunt import *
o_ = Draw("o_")
for x, f in ((-56, "E"), (-50, "W"), (-44, "E")): o_.put("o", "big-mining-drill", x, -236, f)
for x in (-53, -41): o_.put("o", "steel-chest", x, -236)
for x in (-53, -47, -41): o_.put("o", "medium-electric-pole", x, -234)
for x in range(-56, -40, 3): o_.put("o", "solar-panel", x + 1, -231)
OUTPOST = o_.layout(); save(OUTPOST, "outpost"); save(only(OUTPOST, {k for k, e in OUTPOST.entities.items() if e.name == "steel-chest"}), "outpost_chests")
t_ = Draw("t_"); t_.put("t", "requester-chest", 120, 19, attrs=asks_attr({"tungsten-carbide": 60, "tungsten-plate": 40})); t_.put("t", "inserter", 120, 20, "N"); 
for y in (25, 28): t_.put("t", "inserter", 119, y, "E"); t_.put("t", "passive-provider-chest", 118, y)      # the old outputs are full of cable and concrete
save(t_.layout(), "metal_feed")
OUT_ = [(10, -148), (-20, -166), (-20, -214), (-34, -230), (-48, -228)]; BACK_ = [(-34, -230), (-20, -214), (-20, -166), (10, -148), (62, -108), (62, -84), (74, -40), (102, -42), (102, 14), (146, 24)]
IN_ = BACK_[::-1][1:-1]
def fetch(minutes):
    """Wait, empty the chests into the trunk (robots take a chest down with all that is in it), set them again, and walk the ore home."""
    return ["  at +%dm" % minutes, "  decon -53,-236,-53,-236 on vulcanus", "  decon -41,-236,-41,-236 on vulcanus", "  at +3m", "  paste out/outpost_chests.fkp @0,0 ghosts on vulcanus", "  at +20s"] + tour(BACK_, 1) + \
        ["  game --file spider.lua trash tungsten-ore", "  at +15m", "  game --file spider.lua list", "  game --file spider.lua requests tungsten-ore=0", "  at +5s"] + tour(IN_ + OUT_, 1)
S5 = {"oil-refinery": 1, "electric-mining-drill": 7, "medium-electric-pole": 40, "pipe-to-ground": 40, "pipe": 70, "requester-chest": 5, "passive-provider-chest": 4, "plastic-bar": 400, "sulfur": 400, "transport-belt": 120, "chemical-plant": 1}; K5 = {"space-platform-foundation": 12}
V5 = {"iron-plate": 100, "copper-plate": 100, "steel-plate": 60, "electronic-circuit": 100, "copper-cable": 160, "plastic-bar": 100, "stone-brick": 20, "iron-gear-wheel": 60, "advanced-circuit": 60, "pipe": 40}
OIL = ["# oil from coal (make_works.py): the raft brings what the island no longer needs, the town makes the plants and the roboport",
     "fifth: game --file lua/route.lua name=raft nauvis:" + ABOARD({**S5, **K5}) + ",carbon>240,firearm-magazine>1750 vulcanus:quiet>36000",
     "on topups repeat 1m when done fifth do game --file lua/topup.lua x=-70 y=-34 platform=raft " + kv({**S5, **K5}), vpad("works_pad", {**S5, "carbon": 260}).strip(),
     "on unloads repeat 1m when done fifth do game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=150 y=21 first=pipe:1 goods=" + ",".join([*S5, "carbon"]),
     "paste out/works_poles.fkp @0,0 ghosts force on vulcanus", "works: paste out/works.fkp @0,0 ghosts force on vulcanus", "[ when built works", "  save works_stand", "]",
     "[ at +5s"] + vjob("E", "advanced-circuit", 400, {}, base=V5) + POLE + ["]", "[ at +25s"] + vjob("S", "pipe", 300, {}, base=V5) + ["]",
     "[ at +15s"] + vjob("W", "chemical-plant", 6, {}, base=V5) + POLE + ["  at +30m"] + vjob("W", "roboport", 3, {}, base=V5) + POLE + ["]"]
if __name__ == "__main__":
    plan = ["# Stage 12 (written by make_metal.py): tungsten by the cartload, and metallurgic science.", "from hunted_four",
     "paste out/metal_feed.fkp @0,0 ghosts on vulcanus", "recipe @122,30 foundry tungsten-plate on vulcanus", "request @126,30 requester-chest tungsten-ore=100 on vulcanus",
     "upgrade @153,45 steel-chest requester-chest on vulcanus", "upgrade @147,45 steel-chest passive-provider-chest on vulcanus", "[ at +2m", "  request @153,45 requester-chest tungsten-ore=200 carbon=100 on vulcanus", "]",
     "[ at +2h      # the first plate has unlocked it", "  recipe @122,23 foundry metallurgic-science-pack on vulcanus", "]",
     "request @117,20 requester-chest iron-plate=100 copper-cable=200 on vulcanus", "request @119,18 requester-chest iron-plate=100 copper-cable=200 on vulcanus",
     "[ when finished_metallurgic", "]",
     "[ at +10s"] + vjob("W", "steel-chest", 40, {"steel-chest": 10}, base=V5) + POLE + ["]", "[ at +50s"] + vjob("S", "passive-provider-chest", 20, {"steel-chest": 10}, base=V5) + ["]",
     "[ at +5s"] + tour(BACK_[4:], 1) + ["  game --file spider.lua trash gun-turret piercing-rounds-magazine", "  game --file spider.lua requests big-mining-drill=3 solar-panel=6 medium-electric-pole=6 steel-chest=4", "  at +8m", "  game --file spider.lua list"] + \
     tour(IN_ + OUT_, 1) + ["  outpost: paste out/outpost.fkp @0,0 ghosts on vulcanus", "  when built outpost", "  save outpost_stands"] + fetch(15) + ["  save first_ore"] + fetch(20) + ["  save second_ore"] + fetch(30) + \
     ["  save third_ore", "  stop", "]", "end 3000m", ""]
    plan = [l for l in plan if "finished_metallurgic" not in l]; i = plan.index("]", plan.index("request @119,18 requester-chest iron-plate=100 copper-cable=200 on vulcanus")); del plan[i]
    open(os.path.join(HERE, "metal.plan"), "w").write("\n".join(plan))
    # hunt5.plan: the oil works while the spider fills the block again and waits for the owner of the tungsten's land
    h = open(os.path.join(HERE, "hunt4.plan")).read().split("\n"); h[0] = "# The third demolisher, and the oil works meanwhile (written by make_metal.py)."; h[1] = "from hunted_two"
    h = [l.replace("at +60m", "at +10s") for l in h if "save hunted_two" not in l]; k = h.index("  stop"); h[k:k] = [l for _ in range(30) for l in ("  at +10m", "  game --file lua/lands.lua -10 -14 8 0")] + ["  save hunted_three"]
    open(os.path.join(HERE, "hunt5.plan"), "w").write("\n".join(h[:2] + OIL + h[2:]))
    # hunt6.plan: the owner of the field comes to whatever is built on its land. The old block is taken up and set again on the dead one's land just south of the ore (places from map/hunt_ground.txt), three guns on the live one's land for bait
    G2_ = [tuple(q) for q in json.load(open(os.path.join(HERE, "map", "hunt_guns2.json")))]; bait = [(-44, -212), (-40, -206), (-36, -200), (-32, -196)]
    b2 = Draw("u_"); [b2.put("u", "gun-turret", x, y, "N") for x, y in G2_]; save(b2.layout(), "hunt_block2"); b3 = Draw("v_"); [b3.put("v", "gun-turret", x, y, "N") for x, y in bait]; save(b3.layout(), "hunt_bait")
    fill10 = [f"  carry piercing-rounds-magazine 10 in @{x - 1},{y - 1} --name gun-turret on vulcanus" for x, y in G2_]
    open(os.path.join(HERE, "hunt6.plan"), "w").write("\n".join(["# The third demolisher, on whose land the tungsten lies.", "from hunted_three", "on watch repeat 10s when done lured do game --file lua/hunt.lua", "[ at +2s"] + tour([(51, -166)], 1) +
      ["  decon %s on vulcanus" % r for r in ("17,-210,74,-171", "17,-161,74,-152", "17,-170,46,-162", "56,-170,74,-162")] + [ "  at +12m"] + tour([(62, -108), (62, -84), (74, -40), (102, -42), (102, 14), (146, 24)], 1) + ["  game --file spider.lua requests gun-turret=240 piercing-rounds-magazine=3400", "  at +10m", "  game --file spider.lua list"] +
      tour([(102, 14), (102, -42), (74, -40), (62, -84), (62, -108), (10, -148), (-20, -166), (-22, -174)], 1) + ["  paste out/hunt_block2.fkp @0,0 ghosts force on vulcanus"] + fill10 + ["  at +16m", "  game --file lua/hunt.lua", "  save block_two"] + tour([(-24, -186)], 1) +
      ["  lured: paste out/hunt_bait.fkp @0,0 ghosts force on vulcanus"] + AMMO(bait) + ["  at +40s"] + tour([(-20, -166), (10, -148)], 1) + [l for _ in range(12) for l in ("  at +5m", "  game --file lua/lands.lua -10 -14 8 0")] + ["  save hunted_four", "  stop", "]", "end 3000m", ""]))
