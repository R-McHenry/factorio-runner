"""The five benches' programme for the station: what each makes, one thing after another. `made` counts from the kit on, so a new plan
runs through what is already done and stops at what is not."""
from hop import hop
from common import limits, LIM
OUT = {"b1": (29, 3), "b2": (26, 13), "b3": (26, 20), "b4": (29, 26), "b5": (25, 31)}
B = lambda b, item, n: limits(x=(*OUT[b], item, n)).strip()
SHELF = limits(a=(17,-69,'processing-unit',60), c=(-48,-12,'electric-engine-unit',400), d=(30,-59,'rocket-fuel',200), e=(31,-58,'low-density-structure',200), f=(0,-61,'concrete',1500), g=(33,-51,'advanced-circuit',300))
AFTER = {"rocket-silo": "  paste out/s10silo.fkp @0,0 ghosts\n  save silo", "cargo-landing-pad": "  paste out/s10pad.fkp @0,0 ghosts"}
def track(b, steps, skip=()):
    out = []
    for item, n, asks in steps:
        if item in skip: continue
        out.append(hop(b, item, **asks).rstrip() + f"\n  {B(b, item, n)}\n  when made {item} >= {n}\n  warn \"{b}: {n} {item}\"" + ("\n" + AFTER[item] if item in AFTER else ""))
    return "[" + "\n".join(out)[1:] + "\n]\n"
S = dict
PROG = {
    "b4": [("steel-chest", 2, S(steel_plate=16)), ("passive-provider-chest", 2, S(steel_chest=2, electronic_circuit=6, advanced_circuit=2)), ("space-platform-foundation", 400, S(steel_plate=200, copper_cable=200))],
    "b1": [("rocket-silo", 1, S(steel_plate=1000, concrete=1000, pipe=100, processing_unit=200, electric_engine_unit=200)), ("solar-panel", 14, S(copper_plate=50, steel_plate=50, electronic_circuit=150)),
           ("electric-furnace", 2, S(steel_plate=20, advanced_circuit=10, stone_brick=20)), ("crusher", 4, S(steel_plate=30, electric_engine_unit=30, low_density_structure=60)),
           ("flying-robot-frame", 60, S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10)), ("construction-robot", 60, S(flying_robot_frame=20, electronic_circuit=40))],
    "b2": [("space-platform-foundation", 400, S(steel_plate=200, copper_cable=200))],
    "b3": [("cargo-landing-pad", 1, S(steel_plate=25, concrete=200, processing_unit=10)), ("space-platform-starter-pack", 1, S(space_platform_foundation=60, steel_plate=20, processing_unit=20)),
           ("asteroid-collector", 5, S(processing_unit=10, electric_engine_unit=16, low_density_structure=40)), ("firearm-magazine", 40000, S(iron_plate=200))],
    "b5": [("copper-cable", 9999999, S(copper_plate=200))],
}
def programme(only=None, skip=()): return "".join(track(b, s, skip) for b, s in PROG.items() if not only or b in only)
GUNS = [l.replace("repeat 40m","repeat 20m") for l in open("s08.plan").read().split("\n") if l.startswith("on g")]
def standing():
    """the rules every play carries: coal for the burner drills, the study list, rounds for the guns, spent cells, concrete's goods"""
    from common import ONS, KEEP
    import os
    g2 = [l.strip() for x in ("guns2.txt", "guns3.txt", "guns5.txt") if os.path.exists(x) for l in open(x)]
    g2 = [f"on gw{i} repeat 10m when time >= 10h do carry firearm-magazine 10 in @{c} --name gun-turret" for i, c in enumerate(g2)]
    return ONS + KEEP + "\n".join(GUNS + g2) + """
on spent repeat 15m when time >= 5h do carry depleted-uranium-fuel-cell 50 out @-12,-14 --name nuclear-reactor --inventory burnt_result
on crew repeat 5m when have construction-robot >= 5 do carry construction-robot 5 in @8,8 --name roboport
on irona repeat 1m when have iron-plate >= 100 do carry iron-plate 100 in @2,44 --name assembling-machine-2
on ironf repeat 1m when have iron-plate >= 800 do carry iron-plate 100 in @-23,-10 --name assembling-machine-1
on ironb repeat 6m when have iron-plate >= 300 do carry iron-plate 50 in @0,33 --name assembling-machine-1
on ironc repeat 6m when have iron-plate >= 300 do carry iron-plate 50 in @3,36 --name assembling-machine-1
on irond repeat 20m when have iron-plate >= 300 do carry iron-plate 50 in @0,39 --name assembling-machine-1
on irone repeat 20m when have iron-plate >= 300 do carry iron-plate 50 in @-3,36 --name assembling-machine-1
on white repeat 10m when have space-science-pack >= 20 do game --file lua/first.lua space-platform-thruster logistic-system planet-discovery-vulcanus
on cabl0 repeat 1m when have copper-cable >= 2500 do carry copper-cable 200 in @-48,19 --name assembling-machine-2
on cabl1 repeat 1m when have copper-cable >= 2500 do carry copper-cable 200 in @-39,2 --name assembling-machine-2
on cabl2 repeat 1m when have copper-cable >= 2500 do carry copper-cable 200 in @-18,21 --name assembling-machine-2
on cabl3 repeat 1m when have copper-cable >= 2500 do carry copper-cable 200 in @23,-70 --name assembling-machine-2
on silo1 repeat 3m when have low-density-structure >= 150 do carry low-density-structure 60 in @40,-81 --name rocket-silo
on silo2 repeat 3m when have processing-unit >= 120 do carry processing-unit 60 in @40,-81 --name rocket-silo
on silo3 repeat 3m when have rocket-fuel >= 150 do carry rocket-fuel 60 in @40,-81 --name rocket-silo
on bat1 repeat 3m when have iron-plate >= 200 do carry iron-plate 20 in @-10,-73 --name chemical-plant
on bat2 repeat 3m when time >= 10h do carry copper-plate 20 in @-10,-73 --name chemical-plant
on bat3 repeat 2m when time >= 10h do carry battery 20 out @-10,-73 --name chemical-plant
on conc1 repeat 6m when time >= 7h55m do carry iron-ore 20 in @-4,-68 --name assembling-machine-2
on conc2 repeat 6m when time >= 7h55m do carry stone-brick 100 in @-4,-68 --name assembling-machine-2
"""
STATION = """[ when made space-platform-starter-pack >= 1
  game --file platform.lua create name=tangle
  when used space-platform-starter-pack >= 1
  warn "the tangle is up"
  at +2m
  game --file out/station_floor.lua surface=platform-1
  at +50m
  paste out/station.fkp @0,0 ghosts on platform-1
  game --file lua/meter.lua surface=platform-1 x=0 y=-5
  request @4,-80 cargo-landing-pad space-science-pack=2000
]
"""
