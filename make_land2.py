"""Stage 17: the landing on Fulgora (from the save `overhead`, the raft standing over it). Writes isle.plan."""
from make_ride import *
P = lambda s: f"  game --file spider.lua {s}"; SX, SY = -58, -80      # sand south of the pad's place
def pod(x, y, items, wait=45): return [P(f"drop platform=raft x={x} y={y} spiders=0 " + " ".join(f"{k}={v}" for k, v in items.items())), f"  at +{wait}s", P(f"empty unit=isle-spider x={x} y={y} radius=8"), "  at +25s"]
FIRST = {"cargo-landing-pad": 1, "roboport": 1, "substation": 7, "accumulator": 24, "lightning-rod": 6, "solar-panel": 4, "steel-plate": 60, "iron-gear-wheel": 100, "storage-chest": 2, "inserter": 1}
if __name__ == "__main__":
    from make_isle2 import Draw as _D; pd = Draw("gp_"); two = {k: v for k, v in C.items() if k != "gun-turret"}; pd.put("p", "cargo-landing-pad", -60, -88, attrs=asks_attr({**{k: v for k, v in {**A, **B}.items() if k not in ("cargo-landing-pad", "gun-turret", "roboport") and k not in two}, **two, "ice": 80})); save(pd.layout(), "isle3_pad")
    plan = ["# Stage 17 (written by make_land2.py): Fulgora. The spider lands, then the pad's pod; the pad takes the rest from the raft.", "from guns_done",
     "on cast repeat 2m when stands lab >= 0 do game --file lua/caster.lua on=vulcanus x=131.5 y=23.5 a=copper-plate b=copper-cable ra=casting-copper rb=casting-copper-cable low=1500",
     f"on legs repeat 1m when stands lab >= 0 do {legs}", "game --file lua/first_ground.lua planet=fulgora x=-50 y=-95 r=5", "paste out/white_off.fkp @0,0 ghosts force on platform-1", "game --file spider.lua drop platform=raft x=60 y=-60 spiders=0 carbon=150      # room for iron ore: without it no oxidizer, and she hung there",
     "on drops repeat 1m when stands lab >= 0 do game --file lua/spider.lua drop platform=raft over=fulgora x=%d y=%d construction-robot=10" % (SX, SY),
     "on lands repeat 1m when stands lab >= 0 do game --file spider.lua deploy surface=fulgora x=%d y=%d radius=8 label=isle-spider" % (SX, SY),
     "[ when arrived isle-spider", P("trash unrequested=no unit=isle-spider") + "      # the last order at home rode along and it threw its robots out", P("requests clear unit=isle-spider"), "  at +2s", P("empty unit=isle-spider x=%d y=%d radius=8" % (SX, SY)), "  at +20s",
     *pod(SX, SY + 1, FIRST), "  paste out/isle2_pad.fkp @0,0 ghosts force on fulgora", "  paste out/isle2_poles.fkp @0,0 ghosts force on fulgora", "  paste out/isle2_first.fkp @0,0 ghosts force on fulgora      # the port beside the pad, and the hand that puts the robots in", "  at +40s", "  save landed_fulgora", P("go unit=isle-spider -46,-94"), "  at +5s", "  when arrived isle-spider",
     "  paste out/isle2_core.fkp @0,0 ghosts force on fulgora", "  at +4m", "  save camp_fulgora", "  paste out/isle2_ring.fkp @0,0 ghosts force on fulgora", "  when research recycling", "  recycled: paste out/isle2_works.fkp @0,0 ghosts force on fulgora", "  save recycling_known", "]",
     f"on loadc repeat 1m when stands lab >= 0 do game --file lua/topup.lua on=vulcanus x=108 y=26 platform=raft leg=8 {kv({k: v for k, v in C.items() if k != 'refined-concrete'})}",
     "[ when done recycled      # the second load: the pad asks for it, the science block goes up as its technologies come", "  paste out/isle3_pad.fkp @0,0 ghosts force on fulgora", "  request @-42,-81 requester-chest steel-plate=60 iron-gear-wheel=80 processing-unit=62 concrete=60 holmium-plate=150 refined-concrete=50 iron-plate=60 battery=20 on fulgora",
     "  paste out/isle3_poles.fkp @0,0 ghosts force on fulgora", "  paste out/isle3a.fkp @0,0 ghosts force on fulgora", "  when research electromagnetic-plant", "  paste out/isle3b.fkp @0,0 ghosts force on fulgora", "  save plant_known", "]",
     "[ at +200h", "  stop", "]", "end 20000m", ""]
    open(os.path.join(HERE, "isle.plan"), "w").write("\n".join(plan))
    # isle_b.plan: the same from the save landed_fulgora on, for the first try built the far port first and had no hand left for the near one
    k = plan.index("  save landed_fulgora"); start = next(n for n, l in enumerate(plan) if l.startswith("[ when arrived isle-spider"))
    b = [plan[0].replace("Fulgora. The spider lands", "Fulgora, from the landing on. The spider lands"), "from landed_fulgora"] + [l for l in plan[2:start] if "first_ground" not in l and "white_off" not in l and "carbon=150" not in l] + ["[ paste out/isle2_first.fkp @0,0 ghosts force on fulgora", "  at +30s"] + plan[k + 1:]
    open(os.path.join(HERE, "isle_b.plan"), "w").write("\n".join(b))
