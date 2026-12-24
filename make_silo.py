"""Stage 10: silo.plan (from town_stands): the raft's third trip (engines, plastic, fuel), a silo made and set on Vulcanus, and the first load the other way."""
from make_growth import *
HUBV = (113, 38)
S3 = {"electric-engine-unit": 200, "plastic-bar": 600, "rocket-fuel": 60, "advanced-circuit": 100, "refined-concrete": 100, "assembling-machine-2": 8, "lab": 7, "requester-chest": 4, "passive-provider-chest": 4, "inserter": 26, "roboport": 1}
BACK = {"foundry": 3, "calcite": 200}
def vbox(side, c=HUBV):
    x, y = c; return {"E": (x + 1, y - 1, x + 4, y + 1), "W": (x - 4, y - 1, x - 1, y + 1), "S": (x - 1, y + 1, x + 1, y + 4), "N": (x - 1, y - 4, x + 1, y - 1)}[side]
VB = {"iron-plate": 100, "copper-plate": 100, "steel-plate": 40, "electronic-circuit": 40, "copper-cable": 80, "plastic-bar": 60, "stone-brick": 20, "iron-gear-wheel": 30, "advanced-circuit": 20}
def vjob(side, item, n, asks, name="v", c=HUBV, base=VB, machine="assembling-machine-2"):
    dr = Draw(f"{name}{side}_"); arm(dr, item, *c, side, item, n, machine=machine, hand="fast-inserter"); f = f"vjob_{c[0]}{side.lower()}_{item}"; save(dr.layout(), f)
    return ["  decon %d,%d,%d,%d on vulcanus" % vbox(side, c), "  at +40s", f"  request @{c[0]},{c[1]} requester-chest {asked({**base, **asks})} on vulcanus", f"  paste out/{f}.fkp @0,0 ghosts on vulcanus"]
def vpad(name, asks):
    p = Draw("q_"); p.put("p", "cargo-landing-pad", 164, 24, attrs=asks_attr(asks)); save(p.layout(), name); return f"  paste out/{name}.fkp @0,0 ghosts force on vulcanus"
def trip(asks, label, rounds=1750):
    """The raft at home takes ASKS aboard and goes; over Vulcanus the pad takes them; the hub empty, she is sent home."""
    h = " and ".join(f"have {k} >= {v}" for k, v in asks.items())
    return [f"[ when {h}", f"  {label}: game --file lua/ask.lua hub=raft least=1 {kv(asks)}", f"  game --file lua/route.lua name=raft nauvis:{ABOARD(asks)},firearm-magazine>{rounds} vulcanus:quiet>36000", "]",
            f"on un{label} repeat 1m when done {label} do game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=150 y=21 first=pipe:1 goods={','.join(asks)}"]
st = Draw("s_"); st.put("s", "inserter", 79, -41, "S", only_("sulfur") + " " + limit_attr("sulfur", 800)); st.put("s", "storage-chest", 79, -42); save(st.layout(), "sulfur_tap")
if __name__ == "__main__":
    plan = ["# Stage 10 (written by make_silo.py): the third trip and a silo on Vulcanus.", "from town_stands", "game --file lua/ask.lua hub=raft", "research military-2", "paste out/sulfur_tap.fkp @0,0 ghosts",
     "[ at +5s"] + job(5, "S", "requester-chest", 6, {}, base5) + job(5, "S", "passive-provider-chest", 6, {}, base5) + ["  game --file lua/now.lua", "]",
     "[ at +5s"] + job(7, "W", "roboport", 2, {"iron-gear-wheel": 45, "advanced-circuit": 45}, A7) + ["  game --file lua/now.lua", "]",
     vpad("silo_pad", S3).strip()] + trip(S3, "third") + \
     ["# the spider throws out the stone and ore it carries (the town's robots take them) and goes round again for the rocks it had no room for",
      "[ game --file spider.lua go 128,34", "  at +10s", "  game --file spider.lua trash stone iron-ore copper-ore", "  at +15m"] + \
     tour([(102, 14), (102, -42), (74, -22), (74, -58), (114, -54), (158, -50), (170, -26), (128, 24)], 110, True) + tour([(150, 48)], 5) + \
     [f"  carry tungsten-ore 50 in @153,45 --name steel-chest --slot {k} on vulcanus" for k in range(1, 16)] + [f"  carry carbon 50 in @153,45 --name steel-chest --slot {k} on vulcanus" for k in range(20, 26)] + ["  save toured_again", "]",
     "[ at +10s"] + vjob("W", "rocket-silo", 1, {"steel-plate": 1000, "concrete": 1000, "pipe": 100, "processing-unit": 200, "electric-engine-unit": 200}) + \
     ["  silo: paste out/town_silo.fkp @0,0 ghosts on vulcanus", "  when built silo", "  at +5m", "  game --file lua/camp_state.lua", "  save second_silo", "  stop", "]", "end 3000m", ""]
    open(os.path.join(HERE, "silo.plan"), "w").write("\n".join(plan))
