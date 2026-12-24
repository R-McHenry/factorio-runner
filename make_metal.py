"""Stage 12: metal.plan (from hunted): three big mining drills on the freed tungsten, the spider for a cart, and metallurgic science in the town."""
from make_hunt import *
o_ = Draw("o_")
for x, f in ((-56, "E"), (-50, "W"), (-44, "E")): o_.put("o", "big-mining-drill", x, -236, f)
for x in (-53, -41): o_.put("o", "steel-chest", x, -236)
for x in (-53, -47, -41): o_.put("o", "medium-electric-pole", x, -234)
for x in range(-56, -40, 3): o_.put("o", "solar-panel", x + 1, -231)
OUTPOST = o_.layout(); save(OUTPOST, "outpost"); save(only(OUTPOST, {k for k, e in OUTPOST.entities.items() if e.name == "steel-chest"}), "outpost_chests")
t_ = Draw("t_"); t_.put("t", "requester-chest", 120, 19, attrs=asks_attr({"tungsten-carbide": 60, "tungsten-plate": 40})); t_.put("t", "inserter", 120, 20, "N"); save(t_.layout(), "metal_feed")
OUT_ = [(10, -148), (-20, -166), (-20, -214), (-34, -230), (-48, -228)]; BACK_ = [(-34, -230), (-20, -214), (-20, -166), (10, -148), (62, -108), (62, -84), (74, -40), (102, -42), (102, 14), (146, 24)]
IN_ = BACK_[::-1][1:-1]
def fetch(minutes):
    """Wait, empty the chests into the trunk (robots take a chest down with all that is in it), set them again, and walk the ore home."""
    return ["  at +%dm" % minutes, "  decon -53,-236,-53,-236 on vulcanus", "  decon -41,-236,-41,-236 on vulcanus", "  at +3m", "  paste out/outpost_chests.fkp @0,0 ghosts on vulcanus", "  at +20s"] + tour(BACK_, 1) + \
        ["  game --file spider.lua trash tungsten-ore", "  at +15m", "  game --file spider.lua list", "  game --file spider.lua requests tungsten-ore=0", "  at +5s"] + tour(IN_ + OUT_, 1)
if __name__ == "__main__":
    plan = ["# Stage 12 (written by make_metal.py): tungsten by the cartload, and metallurgic science.", "from hunted",
     "paste out/metal_feed.fkp @0,0 ghosts on vulcanus", "recipe @122,30 foundry tungsten-plate on vulcanus", "request @126,30 requester-chest tungsten-ore=100 on vulcanus",
     "upgrade @153,45 steel-chest requester-chest on vulcanus", "upgrade @147,45 steel-chest passive-provider-chest on vulcanus", "[ at +2m", "  request @153,45 requester-chest tungsten-ore=200 carbon=100 on vulcanus", "]",
     "request @117,20 requester-chest iron-plate=100 copper-cable=200 on vulcanus", "request @119,18 requester-chest iron-plate=100 copper-cable=200 on vulcanus",
     "[ when finished_metallurgic", "]",
     "[ at +5s"] + vjob("E", "advanced-circuit", 400, {"plastic-bar": 100, "copper-cable": 100, "electronic-circuit": 100}) + POLE + ["]",
     "[ at +5s"] + tour(BACK_[4:], 1) + ["  game --file spider.lua trash gun-turret piercing-rounds-magazine", "  game --file spider.lua requests big-mining-drill=3 solar-panel=6 medium-electric-pole=6 steel-chest=4", "  at +8m", "  game --file spider.lua list"] + \
     tour(IN_ + OUT_, 1) + ["  outpost: paste out/outpost.fkp @0,0 ghosts on vulcanus", "  when built outpost", "  save outpost_stands"] + fetch(15) + ["  save first_ore"] + fetch(20) + ["  save second_ore"] + fetch(30) + \
     ["  save third_ore", "  stop", "]", "end 3000m", ""]
    plan = [l for l in plan if "finished_metallurgic" not in l]; i = plan.index("]", plan.index("request @119,18 requester-chest iron-plate=100 copper-cable=200 on vulcanus")); del plan[i]
    open(os.path.join(HERE, "metal.plan"), "w").write("\n".join(plan))
