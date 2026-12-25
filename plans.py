"""Writes the plans, stage by stage (s1.plan, s2.plan ...). A stage starts from the save of the one before."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
G = lambda s: f"  game --file lua/{s}"
DONE = {}      # crafts each machine has been told to do so far
def job(x, y, recipe, n, asm="assembling-machine-1", wait=True, item=None):
    """The machine on that cell makes a recipe until N more of its item have been made in all; the next line waits for them."""
    item = item or recipe; DONE[item] = DONE.get(item, 0) + n
    return [f"  recipe @{x},{y} {asm} {recipe}"] + ([f"  when made {item} >= {DONE[item]}"] if wait else [])
def rehand(x, y, d, kind="fast-inserter"):
    """A hand that still holds what the last recipe wanted is taken up by robots and set down again."""
    DONE["hand"] = DONE.get("hand", 0) + 1; h = f"h{DONE['hand']}"
    return ["  when robots construction idle >= 15", f"  decon {x},{y},{x},{y}", "  at +30s", f"  {h}: paste {kind} @{x},{y} {d} ghosts", f"  when built {h}"]
def ask(x, y, **kv): return [f"  request @{x},{y} requester-chest " + " ".join(f"{k.replace('_', '-')}={v}" for k, v in kv.items())]
def paste(name, tag=None): return [f"  {tag + ': ' if tag else ''}paste out/{name}.fkp @0,0 ghosts", G("wireup.lua surface=gleba")]
def go(x, y): return [G(f"spider.lua go {x},{y}"), "  at +25s", G(f"spider.lua go {x},{y}"), "  at +6s"]
def home(): return go(84, 119) + go(84, 119)
def fetch(x, y, what, mins, again=0):
    o = go(x, y)
    for i in range(1 + again): o += [G(f"pick.lua {what}"), f"  at +{mins}m"]
    return o + [G("spi.lua")]
def block(title, *parts):
    L = [l for p in parts for l in p]
    while L[-1].strip().startswith(("at ", "when ")): L.pop()
    return ["[ # " + title] + L + ["]"]
def load(**kv):
    """Into the spider, two kinds at a time: an order of many kinds arrives in part."""
    k = [f"{a.replace('_', '-')}={n}" for a, n in kv.items()]; o = []
    for i in range(0, len(k), 2): o += [G("load.lua " + " ".join(k[i:i + 2])), "  at +50s"]
    for i in range(0, len(k), 4): o += [G("load.lua " + " ".join(k[i:i + 4])), "  at +40s"]      # what did not arrive the first time
    return o + [G("spi.lua")]
SEED = ["on seedi repeat 5m when have jellynut >= 40 do carry jellynut 30 in @20,94"]      # a bacteria culture dies when its belt stands still for a minute
def plan(name, start, blocks, end, save=None):
    t = [f"# written by plans.py"] + ([f"from {start}"] if start else []) + [l for b in blocks for l in b] + [f"end +{end}", ""]
    open(os.path.join(HERE, name + ".plan"), "w").write("\n".join(t))

IRON1, IRON2, IRON3 = (143, -76), (204, -40), (243, -78)
unload = lambda m=4, keep="": [G("unload.lua" + (f" keep={keep}" if keep else "")), f"  at +{m}m"]
plan("s1", None, [
    block("the reactor first, two cells carried in by hand while the robots are full; six panels cannot feed a port's chargers", ["  pl: paste out/plant.fkp @0,0 ghosts"], paste("plantpoles"), ["  when built pl", "  carry uranium-fuel-cell 2 in @80,77",
        "  at +4m"], paste("int", "i"), paste("labs1", "lb"), [G("pick_base.lua copper-stromatolite 56,116,84,144"), "  when built i"], job(47, 95, "stone-furnace", 10), ask(50, 95, iron_plate=100, copper_plate=60), rehand(49, 95, "E"), job(47, 95, "iron-gear-wheel", 90),
        ask(50, 95, iron_plate=50, copper_plate=50, electronic_circuit=20, iron_gear_wheel=20, transport_belt=8), rehand(49, 95, "E"), job(47, 95, "lab", 2), rehand(49, 95, "E"),
        ["  research automation logistic-science-pack gun-turret steel-processing logistics"], job(47, 95, "automation-science-pack", 10), rehand(49, 95, "E"), ["  when research automation"],
        ask(50, 95, iron_plate=100, copper_plate=100, electronic_circuit=20, iron_gear_wheel=20), job(47, 95, "assembling-machine-1", 8), rehand(49, 95, "E"), job(47, 95, "iron-gear-wheel", 1, wait=False), paste("f1"), paste("red", "r"), ["  when built r"],
        paste("labs2")),
    block("smelters as soon as there is power; fuel for them is the wood of the plateau", ["  at +5m"], paste("s1a", "a"), ["  at +2m", G("pick_base.lua trees 15,46,124,154")]),
    block("the spider and the first iron", fetch(*IRON1, "iron-stromatolite", 5, 1), home(), unload(3), fetch(*IRON3, "iron-stromatolite", 15, 1), home(), unload(5), ["  when research logistic-science-pack", "  save s1"]),
], "80m")

GUNS = "140,218 142,218 144,218 146,217"
carry = lambda item, n, x, y: [f"  carry {item} {n} in @{x},{y}"]
plan("s2", "s1", [
    block("green packs, the second bench, more labs, the living part", paste("green"), paste("f2"), paste("labs2"), paste("s2b"), paste("portw", "pw"), ["  when built pw", "  at +1m"], [G("pick_base.lua trees 1,36,81,144")],
        ask(50, 95, iron_plate=60, copper_plate=50, pipe=10), rehand(49, 95, "E"), job(47, 95, "pipe-to-ground", 2), paste("water1"), paste("bio1"), ask(50, 95, iron_plate=100, copper_plate=100), rehand(49, 95, "E"), job(47, 95, "iron-gear-wheel", 1, wait=False)),
    block("studies", ["  research landfill"]),
    block("ten nutrients out of spoilage open the biochamber before any egg is taken", ["  when done fruit"], ask(67, 82, iron_ore=100, wood=20), ask(50, 95, iron_plate=100, copper_plate=50, spoilage=170), ["  when made gun-turret >= 4", "  paste out/w_open.fkp @0,0 ghosts"], rehand(49, 95, "E"), ["  recipe @47,95 assembling-machine-1 nutrients-from-spoilage"]),
    block("the spider: more iron, then fruit off wild trees, then eggs",
        fetch(155, 106, "yumako-tree max=14", 2), fetch(272, -96, "jellystem max=11", 3), fetch(132, 44, "copper-stromatolite", 5, 1), fetch(204, -40, "iron-stromatolite", 5, 1), fetch(174, -34, "iron-stromatolite", 6), fetch(139, -151, "iron-stromatolite", 5, 1), home(), unload(14), fetch(283, -54, "iron-stromatolite", 7), fetch(307, -155, "iron-stromatolite", 5, 1), home(), unload(14),
        ["  when made gun-turret >= 4 and made firearm-magazine >= 40 and research landfill and made landfill >= 6"], fetch(155, 106, "yumako-tree max=16", 2), fetch(272, -96, "jellystem", 3), home(), ["  fruit: "+G("unload.lua").strip(), "  at +9m"],
        ["  when research biochamber"], ask(50, 95, iron_plate=100, copper_plate=50), ["  ready: " + G("load.lua gun-turret=4 firearm-magazine=40").strip(), "  at +2m", G("spi.lua")], go(142, 200), ["  at +20s", G(f"guns.lua rounds=10 {GUNS}"), "  at +2m", G("loot.lua")], go(142, 219), [G("loot.lua"), "  at +1m", G("guns.lua back 138,213,148,220"),], [G("spi.lua")], home(), ["  save s2"]),
], "170m")
PUT = lambda item, n, x, y: G(f"putin.lua item={item} n={n} at={x},{y}")
plan("s3", "s2", [
    block("the eggs home; three into the machine that makes chambers, the fourth waits for the breeder", [G("unload.lua only=pentapod-egg"), "  bf: paste out/bf.fkp @0,0 ghosts", "  nb: paste out/nb.fkp @0,0 ghosts"], paste("eggs", "eg"), ["  paste out/s_open.fkp @0,0 ghosts"], ask(50, 95, iron_plate=100, electronic_circuit=20, landfill=3, nutrients=10, spoilage=170), job(51, 99, "biochamber", 3, wait=False), [PUT("pentapod-egg", 3, 51, 99)],
        ["  when built bf", "  carry nutrients 6 in @22,69", "  carry spoilage 100 in @2,75", "  when built nb", "  carry nutrients 5 in @8,75", "  when built eg", PUT("pentapod-egg", 1, 17, 75), "  carry nutrients 5 in @17,75", PUT("nutrients", 30, 17, 75)], ask(50, 95, iron_plate=100, electronic_circuit=20, landfill=3, spoilage=170), ["  when made pentapod-egg >= 2"]),
    block("the spider for jellynut at once", ["  at +1m30s"], fetch(301, -190, "jellystem", 4), home(), unload(3), ["  save s3"]),
    block("guns by the eggs, a nutrient tap", ["  decon 66,100,66,101", "  gu: paste out/guard.fkp @0,0 ghosts", "  when built gu", "  carry firearm-magazine 10 in @34,76", "  carry firearm-magazine 10 in @13,76", "  when robots construction idle >= 15"], paste("tap")),
], "22m")
chamber = lambda n: [PUT("pentapod-egg", n, 51, 99)]
plan("s4", "s3", [SEED,
    block("yumako close by (a trip to the iron at 221,-199 brought something home that wrecked the base)", fetch(180, 125, "yumako-tree", 4), home(), unload(3)),
    block("six more chambers, then the breeding ends: the last eggs go into packs", paste("nbloop"), paste("reserve"), ["  paste out/s_open.fkp @0,0 ghosts"], ask(50, 95, iron_plate=100, electronic_circuit=20, landfill=3, nutrients=10, spoilage=100), chamber(3), ["  when have biochamber >= 2", "  paste out/gates.fkp @0,0 ghosts", "  decon 18,69,18,69", "  decon 26,69,26,69", "  at +10s", "  pu: paste out/pulp.fkp @0,0 ghosts", "  when built pu", "  carry nutrients 5 in @18,69", "  carry nutrients 5 in @26,69"],
        chamber(1), paste("iron1", "i1"), paste("ironline", "il"), ["  carry jellynut 60 in @20,94", "  when built i1"], chamber(2), paste("agri", "ag"), ["  when built ag", "  when made biochamber >= 9", "  decon 22,75,22,75", "  decon 19,76,19,76", "  at +20s", PUT("pentapod-egg", 3, 26, 75), "  at +40s", PUT("pentapod-egg", 4, 26, 75)],
        ask(67, 115, iron_plate=100, spoilage=100), ask(50, 95, iron_plate=50, electronic_circuit=20, landfill=3, steel_plate=20, spoilage=40), rehand(49, 95, "E"), job(47, 95, "agricultural-tower", 2), ask(67, 115, copper_ore=100, spoilage=100), ask(50, 95, iron_plate=100, copper_plate=100), rehand(49, 95, "E"), ["  recipe @47,95 assembling-machine-1 iron-gear-wheel", "  paste out/w_gear.fkp @0,0 ghosts", "  recipe @51,99 assembling-machine-1 electronic-circuit", "  paste out/s_circ.fkp @0,0 ghosts", "  at +1m"], ["  carry jellynut 30 in @20,94", "  save s4"]),
    block("spoilage and bioflux as fuel", ["  decon 65,101,65,101", "  decon 2,75,2,76", "  at +40s", "  paste out/open.fkp @0,0 ghosts"], ask(67, 82, iron_ore=100, spoilage=100, wood=20)),
    ["research automation-2 engine advanced-material-processing fluid-handling oil-gathering plastics electric-energy-distribution-1"],
], "45m")
JN = 20
plan("s5", "s4", [SEED + ["on seedc repeat 7m when have yumako >= 40 do carry yumako 15 in @4,94"],
    block("the jellynut farm: panels off the base (the reactor carries it), tower, seeds, four guns; the spider waits for the first crop; green packs wait, they eat every inserter", ask(60, 105, transport_belt=20), [G("pick_base.lua solar-panel 69,105,80,113")] + [f"  decon {c},{c}" for c in ("17,73", "17,77", "19,75", "18,77", "24,76", "28,75", "26,73")] + ["  when have solar-panel >= 6 and have inserter >= 2 and have fast-inserter >= 2", "  when robots construction idle >= 15"], load(solar_panel=6, agricultural_tower=1, inserter=2, fast_inserter=1, iron_chest=3, medium_electric_pole=5, jellynut_seed=JN, gun_turret=4, firearm_magazine=40), go(268, -108), ["  fj: paste out/farmj.fkp @0,0 ghosts", G("guns.lua rounds=10 262,-111 259,-111 270,-112 256,-111"), "  at +1m", G("wireup.lua surface=gleba"), G("putinto.lua item=jellynut-seed n=20 at=273,-103"), "  at +9m", G("take.lua item=jellynut box=266,-104,268,-101"), "  at +2m30s", G("spi.lua")], home(), unload(2), [G("spi.lua"), "  save s5"], ask(60, 105, inserter=20, transport_belt=20)),
    block("the yumako farm, in robots' reach", ["  at +2m", "  decon 29,75,29,75", "  at +30s", "  fy: paste out/farmy.fkp @0,0 ghosts", G("wireup.lua surface=gleba"), "  when built fy", "  carry yumako-seed 40 in @144,121", "  when have inserter >= 8"], paste("iron2", "i2"), ["  when built i2", "  when have inserter >= 10"], paste("copper1", "c1"), paste("copperline", "cl"), ["  carry yumako 60 in @4,94", "  when built c1"]),
], "36m")

def courier(n, seeds=40):
    """The spider's round to the jellynut farm: seeds there, fruit back (about seven minutes)."""
    o = []
    for i in range(n): o += [G("take.lua item=jellynut-seed box=23,91,23,91"), G("take.lua item=yumako-seed box=1,91,1,91"), "  at +20s"] + load(jellynut_seed=seeds) + go(268, -108) + [G(f"putinto.lua item=jellynut-seed n={seeds} at=273,-103"), G("take.lua item=jellynut box=266,-104,268,-101"), "  at +2m30s"] + home() + unload(1)
    return o
CHEM = ["on plas repeat 4m when have plastic-bar < 150 do recipe @14,69 biochamber bioplastic", "on sulf repeat 5m when have sulfur < 60 and have plastic-bar >= 150 do recipe @14,69 biochamber biosulfur"]
FEED = SEED + ["on unjam repeat 45s when time >= 1m do game --file lua/unjam.lua", "on seedc repeat 7m when have yumako >= 40 do carry yumako 15 in @4,94", "on seedy repeat 6m when have yumako-seed >= 10 do carry yumako-seed 10 in @144,121"]
plan("s6", "s5", [FEED,
    block("the jellynut round", ask(60, 105, inserter=20, transport_belt=20), courier(8), ["  save s6"]),
    block("yumako by belt, so that the robots are free", paste("ybelt", "yb"), ["  when built yb", "  at +3m"], ask(30, 64, jellynut=60)),
    block("rocket fuel for the furnaces, eight more of them", ["  decon 2,66,2,66", "  decon 26,75,26,75", "  at +40s", "  paste out/icf.fkp @0,0 ghosts"], paste("sink"), ["  decon 2,76,2,76", "  at +20s", "  paste out/open.fkp @0,0 ghosts"], paste("rf", "rf"), paste("twice"), paste("s1c"), ["  when built rf", "  when have rocket-fuel >= 5"], ask(67, 82, iron_ore=100, spoilage=20, rocket_fuel=10), ask(67, 115, iron_plate=100, rocket_fuel=10), ["  when have steel-plate >= 60"], ask(67, 115, copper_ore=100, rocket_fuel=10)),
    ["request @67,115 requester-chest iron-plate=100 rocket-fuel=10"],
    block("oil: one well, to open its processing", ["  when research oil-gathering"], ask(50, 95, iron_plate=100, copper_plate=60, steel_plate=5, iron_gear_wheel=10, electronic_circuit=5, pipe=10), rehand(49, 95, "E"), job(47, 95, "pumpjack", 1), ask(50, 95, iron_plate=100, copper_plate=100), rehand(49, 95, "E"), ["  recipe @47,95 assembling-machine-1 iron-gear-wheel", "  op: paste out/oil.fkp @0,0 ghosts", G("wireup.lua surface=gleba")]),
    block("labs", paste("labs3")),
    ["on keep repeat 1m when alert no-research do research electric-mining-drill plastics sulfur-processing advanced-circuit chemical-science-pack concrete", "research electric-mining-drill fluid-handling oil-gathering plastics"],
], "70m")

RAID = "74,-79 72,-79 76,-79 72,-76".split(); RAID = " ".join("-" + q for q in RAID)
plan("s7", "s6", [FEED,
    ["request @60,105 requester-chest inserter=20 transport-belt=20 copper-plate=20", "research advanced-oil-processing battery lubricant electric-engine low-density-structure concrete"],
    block("the jellynut round", courier(14)),
    block("a stone mine north of the base", ["  when research electric-mining-drill"], ask(50, 95, iron_plate=100, iron_gear_wheel=30, electronic_circuit=20), rehand(49, 95, "E"), job(47, 95, "electric-mining-drill", 6), ask(50, 95, iron_plate=100, copper_plate=100), rehand(49, 95, "E"), ["  recipe @47,95 assembling-machine-1 iron-gear-wheel", "  decon 22,74,22,74", "  at +40s"], paste("mine", "mi")),
    block("engines, pipe, blue packs on the first two benches", ["  recipe @63,95 assembling-machine-1 engine-unit", "  recipe @60,92 assembling-machine-1 engine-unit", "  recipe @78,119 assembling-machine-1 chemical-science-pack", "  recipe @75,122 assembling-machine-1 chemical-science-pack", "  recipe @75,116 assembling-machine-1 pipe", "  paste out/f12.fkp @0,0 ghosts"], ask(60, 95, iron_plate=50, iron_gear_wheel=30, electronic_circuit=30, transport_belt=8, steel_plate=10, pipe=20), ask(75, 119, iron_plate=30, stone=100, engine_unit=8, advanced_circuit=12, sulfur=8), ask(58, 76, automation_science_pack=10, logistic_science_pack=10, chemical_science_pack=10)),
    block("advanced circuits on two sides of the red bench, their cable on one of the green", ["  recipe @47,105 assembling-machine-1 advanced-circuit", "  recipe @50,102 assembling-machine-1 advanced-circuit", "  recipe @57,105 assembling-machine-1 copper-cable"], ask(50, 105, copper_plate=30, iron_gear_wheel=30, electronic_circuit=20, plastic_bar=20, copper_cable=40), ["  decon 64,101,64,101"]),
    ["on stee repeat 3m when have steel-plate < 200 do request @67,115 requester-chest iron-plate=100 rocket-fuel=10", "on stno repeat 3m when have steel-plate >= 300 do request @67,115 requester-chest copper-ore=100 rocket-fuel=10", "request @67,82 requester-chest spoilage=20 rocket-fuel=10", "paste out/rfs.fkp @0,0 ghosts"],
    block("the breeder's chamber turns to plastic and sulfur", ["  decon 14,70,14,70", "  decon 17,75,17,75"], paste("chem1", "ch"), ["  at +30s", "  bp: paste out/bp.fkp @0,0 ghosts"]),
    CHEM, ["on keep repeat 1m when alert no-research do research advanced-oil-processing battery lubricant electric-engine low-density-structure concrete robotics processing-unit logistic-robotics advanced-material-processing-2"],
    ["[ # the save", "  at +99m", "  save s7", "]"],
], "100m")

FEED2 = [q.replace("repeat 5m when have jellynut >= 40", "repeat 15m when have jellynut >= 40").replace("repeat 7m when have yumako", "repeat 20m when have yumako") for q in FEED]
def mk(item, n, asm="assembling-machine-1", **kv):
    """The first bench's west machine makes an item until the base holds N of it."""
    base = dict(iron_plate=100, copper_plate=100); base.update(kv)
    return ask(50, 95, **base) + rehand(49, 95, "E") + [f"  recipe @47,95 {asm} {item}", G(f"cap.lua at=47,97 item={item} n={n + 5}"), f"  when have {item} >= {n}"]
GEARS = lambda: ask(50, 95, iron_plate=100, copper_plate=100) + rehand(49, 95, "E") + ["  recipe @47,95 assembling-machine-1 iron-gear-wheel", G("cap.lua at=47,97 item=iron-gear-wheel n=300")]
def stage8(hours):
    up = "game --file lua/upgrade.lua to=assembling-machine-2 "
    return [FEED, CHEM,
    [f"on fu{q} repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 4 in @{q},92" for q in (49, 51, 53, 55)],
    ["on keep repeat 1m when alert no-research do research flammables rocket-fuel military physical-projectile-damage-1 military-2 physical-projectile-damage-2 rocket-silo", "on kee2 repeat 1m when alert no-research do research weapon-shooting-speed-1 weapon-shooting-speed-2 solar-energy research-speed-1 worker-robots-speed-2", "research flammables rocket-fuel"],
    block("the jellynut round", courier(int(hours * 60 / 6.9))),
    block("copper alone in its smelter; steel beside the iron", ask(60, 105, transport_belt=20), [q for q in mk("fast-inserter", 0, inserter=16, electronic_circuit=30) if "when have" not in q], ["  at +5m"], GEARS(), ask(60, 105, inserter=20, transport_belt=20, copper_plate=20), paste("ytap"), ["  request @67,115 requester-chest copper-ore=100 rocket-fuel=10", "  decon 56,114,63,115", "  decon 56,119,63,120", "  decon 57,117,66,117", "  at +1m", "  paste out/s2r.fkp @0,0 ghosts", "  decon 23,65,23,65", "  paste out/s8c.fkp @0,0 ghosts", "  decon 50,84,50,84", "  at +20s", "  paste out/s8d.fkp @0,0 ghosts", G("wireup.lua surface=gleba"), "  request @67,82 requester-chest rocket-fuel=10"], paste("steel", "st"), ["  when built st"] + [f"  carry rocket-fuel 4 in @{q},92" for q in (49, 51, 53, 55)] + ["  paste out/s8a.fkp @0,0 ghosts", "  decon 53,99,54,99", "  at +40s"], paste("s8b")),
    block("a second circuit bench on the reactor's chest: the cells wait in a plain chest", ["  decon 76,77,76,77", "  decon 31,76,31,77", "  at +1m", "  ce: paste out/cells.fkp @0,0 ghosts", "  when built ce", "  game --file lua/putinto.lua item=uranium-fuel-cell n=85 at=76,77", "  at +1m"], paste("c2", "c2")),
    block("better machines for blue packs, advanced circuits, engines", ["  when built c2", "  at +5m", "  when have iron-gear-wheel >= 190 and have electronic-circuit >= 150"], ask(50, 95, iron_plate=100, copper_plate=100, iron_gear_wheel=30, electronic_circuit=20), rehand(49, 95, "E"), ["  recipe @47,95 assembling-machine-1 assembling-machine-1", "  when have assembling-machine-1 >= 8"], rehand(49, 95, "E"),
        ask(50, 95, iron_plate=100, copper_plate=100, iron_gear_wheel=30, electronic_circuit=20, steel_plate=20, assembling_machine_1=5), ["  recipe @47,95 assembling-machine-1 assembling-machine-2", "  when have assembling-machine-2 >= 7"], ask(50, 95, iron_plate=100, copper_plate=100), rehand(49, 95, "E"), ["  recipe @47,95 assembling-machine-1 iron-gear-wheel", "  recipe @72,119 assembling-machine-1 chemical-science-pack", "  paste out/f2b.fkp @0,0 ghosts", "  " + up + "78,119 75,122 72,119 47,105 50,102 63,95 60,92"], ask(75, 119, iron_plate=30, engine_unit=12, advanced_circuit=18, sulfur=8)),
    [f"[ # the save", "  when research rocket-silo", "  save s8", "]"]]
import sys
H8 = float(os.environ.get("H8", "5"))
plan("s8", "s7", stage8(H8), f"{int(H8 * 60)}m")

ROT = ["on rot repeat 5m when time >= 1m do game --file lua/rot.lua n=250"]
FUELUP = ["  recipe @30,69 biochamber rocket-fuel-from-jelly", G("turn.lua at=30,69 dir=0"), G("cap.lua at=31,64 item=jellynut n=300 above=1"), G("cap.lua at=28,69 item=jellynut n=60 above=1")]
STEELUP = paste("steel2") + [G("cap.lua at=20,98 item=stone-brick n=100"), G("cap.lua at=20,100 item=stone-brick n=100"), "  carry stone 50 in @19,98", "  carry stone 50 in @19,100", "  when have stone-brick >= 45", "  carry stone 50 in @19,98", "  carry stone 50 in @19,100", "  when have stone-brick >= 70"] + mk("steel-furnace", 4, steel_plate=30, stone_brick=40) + GEARS() + [G("upgrade.lua to=steel-furnace 49,92 51,92 53,92 55,92")]
def mkx(item, n, wait, **per):
    """N of an item out of exactly N times its goods: laid in the chest while no hand stands, then the asking ends, then the hand. (With a standing order the machine loads two more crafts, and the next recipe destroys them.)"""
    return ["  when " + " and ".join(f"have {k.replace('_', '-')} >= {v * n}" for k, v in per.items() if k != "electronic_circuit") , "  when robots construction idle >= 15", "  decon 49,95,49,95", "  at +30s"] + ask(50, 95, **{k: v * n for k, v in per.items()}) + [f"  at +{wait}m"] + ask(50, 95, stone=1) + [f"  recipe @47,95 assembling-machine-1 {item}", G(f"cap.lua at=47,97 item={item} n=999")] + rehand(49, 95, "E") + [f"  when have {item} >= {n}"]
def stage9(hours):
    return [FEED, CHEM, ROT, ["request @60,95 requester-chest iron-plate=50 iron-gear-wheel=30 electronic-circuit=30 transport-belt=8 steel-plate=10 pipe=20"],
    block("packs laid by", ["  when built sm", "  decon 58,76,58,76", "  paste out/packs.fkp @0,0 ghosts"]), [f"on fu{q} repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 4 in @{q},92" for q in (49, 51, 53, 55)],
    ["on keep repeat 1m when alert no-research do research worker-robots-speed-2 research-speed-1 research-speed-2 worker-robots-speed-2 worker-robots-storage-2 mining-productivity-1", "on fuc repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 3 in @48,65"],
    block("the jellynut round", courier(int(hours * 60 / 6.9))),
    [f"on fs{q} repeat 50m when made boiler >= 4 do carry rocket-fuel 3 in @19,{q}" for q in range(98, 111, 2)],
    block("parts for the workshops, one after the other", mk("stone-furnace", 9, stone=50), mk("steel-chest", 2, steel_plate=60), mk("storage-chest", 2, steel_chest=2, electronic_circuit=10, advanced_circuit=2), ["  decon 17,84,18,84", "  at +1m"], paste("smelt", "sm"), GEARS(), ["  when built sm"] + [f"  carry rocket-fuel 3 in @19,{q}" for q in range(98, 111, 2)] + ["  at +10m", "  decon 67,115,67,115", "  when have iron-gear-wheel >= 150"], mk("assembling-machine-1", 10, iron_gear_wheel=30, electronic_circuit=20), mk("assembling-machine-2", 8, iron_gear_wheel=30, electronic_circuit=20, steel_plate=20, assembling_machine_1=7), GEARS(), ["  when have iron-gear-wheel >= 100"],
        mk("chemical-plant", 1, iron_gear_wheel=10, electronic_circuit=10, steel_plate=10, pipe=10), mk("steel-chest", 10, steel_plate=60), mk("storage-chest", 10, steel_chest=10, electronic_circuit=30, advanced_circuit=10), mk("pipe-to-ground", 2, pipe=20), mk("fast-inserter", 10, inserter=8, electronic_circuit=20), GEARS(),
        ["  at +10s"], paste("conc", "co"), ["  when built co", "  carry rocket-fuel 3 in @48,65"],
        mk("stone-furnace", 6, stone=30), mk("boiler", 4, stone_furnace=6, pipe=20), mk("heating-tower", 2, boiler=4, heat_pipe=10, concrete=40), mk("assembling-machine-2", 1, iron_gear_wheel=30, electronic_circuit=20, steel_plate=10, assembling_machine_1=1), GEARS(), ["  request @30,64 requester-chest jellynut=150"], paste("burn", "bu"), paste("yard", "ya"), ["  when have logistic-science-pack >= 520 and have chemical-science-pack >= 520", "  decon 75,119,75,119", "  request @60,105 requester-chest copper-plate=200", "  at +1m"], mk("pipe", 500), GEARS(), paste("lube"), paste("ee", "ee"), ["  when built ee",
        "  when have electric-engine-unit >= 299", "  decon 38,57,38,57", "  at +1m"], paste("found", "fo"), [G("cap.lua at=55,46 item=space-platform-foundation n=100"), G("cap.lua at=51,49 item=space-platform-foundation n=100")] + FUELUP, STEELUP, ["  when have electric-engine-unit >= 230 and have processing-unit >= 200 and have concrete >= 1000 and have steel-plate >= 1050 and have iron-gear-wheel >= 150"],
        mkx("rocket-silo", 1, 20, steel_plate=1000, processing_unit=200, electric_engine_unit=200, pipe=100, concrete=1000), GEARS(), paste("silo", "si"), ["  when built si", "  save s9"]),
    ]
def stage9b(hours):      # goes on from t3: everything stands but the silo
    a = stage9(hours); b = a[-1]; j = next(k for k, x in enumerate(b) if x.strip().startswith("when have electric-engine-unit >= 230")); return [x for x in a[:-1] if "packs laid" not in str(x)] + [[b[0]] + [G("cap.lua at=55,46 item=space-platform-foundation n=100")] + FUELUP + [G("cap.lua at=51,49 item=space-platform-foundation n=100"), G("take.lua item=steel-plate box=52,49,52,49")] + b[j:]]
def stage10(hours):      # real: the platform's goods, the flights, the pad, the packs down, the labs
    return [FEED, CHEM, ROT, [f"on fu{q} repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 4 in @{q},92" for q in (49, 51, 53, 55)] + [f"on fs{q} repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 3 in @19,{q}" for q in range(102, 111, 2)] + ["on fuc repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 3 in @48,65"],
    block("the jellynut round", courier(int(hours * 60 / 6.9))),
    [G("cap.lua at=55,46 item=space-platform-foundation n=300").strip(), G("cap.lua at=51,49 item=space-platform-foundation n=300").strip(), G("cap.lua at=28,69 item=jellynut n=60 above=1").strip()],
    [G("bar.lua at=52,49 slots=1").strip(), G("take.lua item=steel-plate box=52,49,52,49").strip(), "request @60,105 requester-chest copper-plate=100"],
    [G(f"cap.lua at={a} item={i} n={n}").strip() for a, i, n in (("62,52", "processing-unit", 900), ("67,57", "processing-unit", 900), ("66,59", "low-density-structure", 900), ("32,69", "rocket-fuel", 700))],
    block("panels need a technology: packs laid into the labs", [G("front.lua solar-energy"), G("labs.lua automation-science-pack=252 logistic-science-pack=252"), "  at +12m", G("labs.lua automation-science-pack=90 logistic-science-pack=90")]),
    block("goods for the platform", [G("cap.lua at=20,98 item=stone-brick n=60"), "  carry stone 50 in @19,98"], mkx("cargo-landing-pad", 1, 5, steel_plate=25, processing_unit=10, concrete=200), paste("pad", "pa"),
        mkx("assembling-machine-1", 3, 3, iron_plate=9, iron_gear_wheel=5, electronic_circuit=3), mkx("assembling-machine-2", 3, 3, assembling_machine_1=1, iron_gear_wheel=5, electronic_circuit=3, steel_plate=2),
        mkx("iron-stick", 48, 1, iron_plate=1), mkx("medium-electric-pole", 12, 3, iron_stick=4, steel_plate=2, copper_cable=2), GEARS(), ["  when have iron-gear-wheel >= 120"], mkx("gun-turret", 6, 3, iron_gear_wheel=10, copper_plate=10, iron_plate=20), GEARS(), ["  when have stone-brick >= 20"], mkx("electric-furnace", 2, 3, steel_plate=10, advanced_circuit=5, stone_brick=10),
        mkx("space-platform-starter-pack", 1, 4, steel_plate=20, processing_unit=20, space_platform_foundation=60), ["  when research solar-energy"], mkx("solar-panel", 10, 9, copper_plate=5, steel_plate=5, electronic_circuit=15), GEARS(), ["  request @60,105 requester-chest copper-plate=100 inserter=20 transport-belt=20"],
        ["  when research space-platform"], mkx("asteroid-collector", 4, 5, processing_unit=5, electric_engine_unit=8, low_density_structure=20), mkx("crusher", 5, 5, steel_plate=10, electric_engine_unit=10, low_density_structure=20), GEARS()),
    ["on sup repeat 30s when made space-platform-starter-pack >= 1 do " + G("supply.lua").strip(), "on wir repeat 1m when research space-platform do " + G("wireup.lua surface=platform-1").strip(), "on col repeat 30s when research space-platform do " + G("collect.lua -3=carbonic+oxide 2=metallic").strip()],
    block("the platform's layouts", ["  when research space-platform", "  at +1m"], PASTE),
    block("packs down, labs", ["  when built pa", "  request @38,46 cargo-landing-pad space-science-pack=504", "  when have space-science-pack >= 50", "  save s10", "  when have space-science-pack >= 504", G("front.lua logistic-system space-platform-thruster"), G("labs.lua automation-science-pack=504 logistic-science-pack=504 chemical-science-pack=504 space-science-pack=504"), "  when research logistic-system", "  save s11"]),
    ]
def stage10b(hours, mark, save):      # picks stage 10 up from a save, from the line MARK of its goods on
    a = stage10(hours); o = ["from " + save]
    for b in a:
        s = str(b)
        if "panels need" in s: continue
        if "goods for the platform" in s: j = next(k for k, x in enumerate(b) if mark in x); b = [b[0]] + GEARS() + b[j:]
        if "packs down" in s: b = [x for x in b if "built pa" not in x]
        o += b
    return o + [f"end +{int(hours * 60)}m", ""]
def stage10c(hours, save):      # the platform flies: only its rules, the packs and the labs
    o = ["from " + save]
    for b in stage10(hours):
        s = str(b)
        if any(k in s for k in ("panels need", "goods for the platform", "platform's layouts")): continue
        if "packs down" in s: b = [x for x in b if "built pa" not in x and "save s10" not in x and ">= 50" != x.strip()[-5:]]
        o += b
    return o + [f"end +{int(hours * 60)}m", ""]
PARTS = dict(electronic_circuit=100, advanced_circuit=20, iron_plate=20, sulfur=20, copper_plate=100, steel_plate=20, plastic_bar=30)
def courier2(n):      # as courier(), but the fruit alone is unloaded: the rot aboard (7,000) kept the robots from it
    return [q for l in courier(n)[:] for q in ([l.replace("unload.lua", "unload.lua only=jellynut")] if "unload.lua" in l else [l])]
def ground(hours):      # the rules that keep the ground alive, whatever is built
    return FEED + CHEM + ROT + ["on kic repeat 4m when have spoilage >= 100 do carry spoilage 50 in @1,78"] + [f"on fu{q} repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 4 in @{q},92" for q in (49, 51, 53, 55)] + [f"on fs{q} repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 3 in @19,{q}" for q in range(102, 111, 2)] + ["on fuc repeat 50m when have rocket-fuel >= 8 do carry rocket-fuel 3 in @48,65"] + block("the jellynut round", courier2(int(hours * 60 / 6.9))) + ["on bu1 repeat 1m when have yumako-seed >= 150 do carry yumako-seed 10 in @39,64", "on bu2 repeat 1m when have yumako-seed >= 150 do carry yumako-seed 10 in @-1,74"] + ["on spe repeat 1h when time >= 20s do " + G("spent.lua").strip()] + ["on fee repeat 45s when time >= 20s do " + G("feedfix.lua").strip()]
SILO = "request @64,42 requester-chest processing-unit=200 low-density-structure=200 rocket-fuel=400"      # the silo's chest as a second bank: the fuel chests hold 960 and no more
def stage13(hours, save):      # the old platform is lost: the thruster's research from the packs on the ground, then a whole new platform's goods, engine and guns with them, then the bank of rocket parts; supply.lua founds the platform when all lies ready
    o = ["from " + save] + ground(hours) + [G(f"cap.lua at={a} item=electric-engine-unit n=90").strip() for a in ("35,55", "41,55")] + [G("bar.lua at=52,49 slots=1").strip()]
    o += [G(f"cap.lua at={a} item={i} n={n}").strip() for a, i, n in (("48,79", "iron-plate", 9000), ("48,89", "iron-plate", 9000), ("62,52", "processing-unit", 1500), ("67,57", "processing-unit", 1500), ("66,59", "low-density-structure", 1050), ("32,69", "rocket-fuel", 1000))]
    o += ["request @38,46 cargo-landing-pad space-science-pack=1200", "request @64,55 requester-chest stone=1", "request @60,105 requester-chest copper-plate=100 inserter=20 transport-belt=20", SILO]
    if save == "s11": o += block("chests", [], mkx("steel-chest", 5, 2, steel_plate=8), mkx("requester-chest", 5, 12, steel_chest=1, electronic_circuit=3, advanced_circuit=1), GEARS(), paste("rq2"), [G("front.lua space-platform-thruster")], paste("eerq"), ["  save s12"])
    o += block("goods for the new platform", ["  when research space-platform-thruster", "  save s13", "  request @75,119 requester-chest iron-plate=30", G("cap.lua at=20,98 item=stone-brick n=60"), "  carry stone 50 in @19,98"],
        [] if save == "s13c" else mkx("chemical-plant", 3, 3, steel_plate=5, iron_gear_wheel=5, electronic_circuit=5, pipe=5), GEARS(), ["  when have iron-gear-wheel >= 120"], mkx("gun-turret", 10, 4, iron_gear_wheel=10, copper_plate=10, iron_plate=20), GEARS(), ["  when have iron-gear-wheel >= 120"], mkx("gun-turret", 10, 4, iron_gear_wheel=10, copper_plate=10, iron_plate=20)[:-1], ["  when have gun-turret >= 19"], GEARS(),
        mkx("assembling-machine-1", 4, 3, iron_plate=9, iron_gear_wheel=5, electronic_circuit=3), mkx("assembling-machine-2", 4, 3, assembling_machine_1=1, iron_gear_wheel=5, electronic_circuit=3, steel_plate=2),
        mkx("iron-stick", 48, 1, iron_plate=1), mkx("medium-electric-pole", 14, 3, iron_stick=4, steel_plate=2, copper_cable=2), GEARS(), ["  when have stone-brick >= 20"], mkx("electric-furnace", 2, 3, steel_plate=10, advanced_circuit=5, stone_brick=10),
        mkx("solar-panel", 10, 9, copper_plate=5, steel_plate=5, electronic_circuit=15), GEARS(), ["  request @60,105 requester-chest copper-plate=100 inserter=20 transport-belt=20"],
        mkx("asteroid-collector", 4, 5, processing_unit=5, electric_engine_unit=8, low_density_structure=20), mkx("crusher", 4, 5, steel_plate=10, electric_engine_unit=10, low_density_structure=20), mkx("thruster", 1, 3, steel_plate=10, processing_unit=10, electric_engine_unit=5), GEARS(), ["  save s14"], ask(64, 55, **PARTS), ["  request @67,115 requester-chest rocket-fuel=10"][:0])
    return o + ["on sup repeat 30s when made thruster >= 1 do " + G("supply.lua").strip(), f"end +{int(hours * 60)}m", ""]
def stage15(hours, save, bench=False, surface="platform-1"):      # the ship: founded out of the bank, built stage by stage, stocked with rounds, sent to Nauvis (all by lua/supply.lua and lua/ship.lua)
    o = ["from " + save] + ground(hours) + ([G("bank_bench.lua").strip()] if bench else [])
    o += ["request @38,46 cargo-landing-pad space-science-pack=100", "on sup repeat 30s when time >= 10s do " + G("supply.lua").strip(), f"on wir repeat 1m when time >= 1m do " + G(f"wireup.lua surface={surface}").strip(), "on col repeat 30s when time >= 1m do " + G("collect.lua -3=carbonic+oxide 2=metallic").strip()]
    o += [f"on rp{n} repeat 2m when time >= 1m do paste out/orb{n}.fkp @0,0 ghosts on {surface}" for n in "gabcd"]
    o += ["on shp repeat 1m when time >= 15m do " + G("ship.lua arm=600 cruise=25").strip(), "on gos repeat 10s when time >= 60m do " + G("ship.lua go=nauvis mags=450 plates=800 rounds=200 fill=20 cruise=25").strip()]
    return o + [f"end +{int(hours * 60)}m", ""]
def stage16(hours, save, then=False, tech="planet-discovery-vulcanus", surface="platform-1"):      # the ship to Nauvis' quiet orbit, where it stocks up by itself; the next planet's research; the voyage there. then=True: goes on from a save with the ship at Nauvis
    fly = "cruise=25 fill=20 rounds=180"
    o = ["from " + save] + ground(hours) + ["request @38,46 cargo-landing-pad space-science-pack=1400", SILO] + block("the research once the ship is off", ["  at +5s" if then else "  at +50m", "  request @75,119 requester-chest iron-plate=30 engine-unit=12 advanced-circuit=18 sulfur=8", "  request @64,55 requester-chest stone=1", G("front.lua " + tech)])
    o += ["on sup repeat 30s when time >= 10s do " + G("supply.lua").strip(), "on wir repeat 1m when time >= 1m do " + G(f"wireup.lua surface={surface}").strip(), "on col repeat 30s when time >= 1m do " + G("collect.lua -3=metallic+carbonic+oxide 2=metallic").strip()]
    o += [f"on rp{n} repeat 2m when time >= 1m do paste out/orb{n}.fkp @0,0 ghosts on {surface}" for n in "gabcd"]
    o += ["on shp repeat 1m when time >= 15s do " + G("ship.lua arm=600 cruise=25").strip(),
        "on tr1 repeat 10s when time >= 2m do " + G("ship.lua trip=1 go=nauvis from=gleba mags=400 stock=720 cruise=25 fill=20 rounds=200").strip(),
        f"on tr2 repeat 10s when research {tech} do " + G(f"ship.lua trip=2 go=vulcanus from=nauvis mags=1500 {fly}").strip()]
    o += block("parts again once the packs are in", [f"  when research {tech}", "  save s16"], ask(64, 55, **PARTS), ["  request @75,119 requester-chest iron-plate=30"])
    return o + [f"end +{int(hours * 60)}m", ""]
def stage18(hours, save, tech="planet-discovery-fulgora", surface="platform-1"):      # Vulcanus and back, space packs made at Nauvis, home with them, the next planet's research, the voyage there
    fly = "cruise=25 fill=20 rounds=180"; o = []; prev = stage16(hours, save, True, tech, surface)
    for l in prev:
        if l.startswith(("on tr1", "on tr2", "on shp")): continue
        o.append(l.replace("front.lua " + tech, "front.lua electric-energy-accumulators " + tech).replace("save s16", "save s18"))
    e = o.pop() if o[-1] == "" else None; end = o.pop()
    voyage = lambda k, what, cond="time >= 15s": f"on tr{k} repeat 10s when {cond} do " + G(f"ship.lua trip={k} {what} {fly}").strip()
    o += [voyage(2, "go=vulcanus from=nauvis mags=1500"), voyage(3, "go=nauvis from=vulcanus mags=0"), voyage(4, "go=gleba from=nauvis packs=740 have=space-science-pack:740 mags=1500"), voyage(5, "go=nauvis from=gleba none=space-science-pack mags=300"), voyage(6, "go=fulgora from=nauvis mags=1500", "research " + tech)]
    return o + [end, ""]
def stage19(hours, save, surface="platform-1"):      # power without uranium; Fulgora and straight back with a full load; rocket parts again
    o = [l for l in stage18(hours, save, "planet-discovery-fulgora", surface) if not l.startswith("on tr") and "front.lua" not in l and "@64,55 requester-chest stone=1" not in l]; end = o[-2]; o = o[:-2]
    o += block("a heating tower at the reactor", paste("heat", "he"), ["  when built he", G("heatwire.lua T=700"), "  at +10m", G("heatwire.lua T=700"), "  save s20"]) + block("research goes on", ["  at +5s", G("front.lua weapon-shooting-speed-1 weapon-shooting-speed-2 research-speed-1 research-speed-2 mining-productivity-1")])
    fly = "cruise=25 fill=20 rounds=180"
    return o + ["on tr6 repeat 10s when time >= 15s do " + G(f"ship.lua trip=6 go=fulgora from=nauvis mags=1750 {fly}").strip(), "on tr7 repeat 10s when time >= 15s do " + G("ship.lua trip=7 go=nauvis from=fulgora cruise=25 fill=20 rounds=100").strip(), end, ""]
def stage21(hours, save, surface="platform-1"):      # production science out of the mall, 75 packs; the ship stays in its harbour
    o = [l for l in stage18(hours, save, "planet-discovery-fulgora", surface) if not l.startswith("on tr") and "front.lua" not in l and "@64,55 requester-chest stone=1" not in l and "save s18" not in l]; end = o[-2]; o = o[:-2]
    o += ["on shp repeat 1m when time >= 15s do " + G("ship.lua cruise=25").strip(), G("cap.lua at=20,98 item=stone-brick n=400").strip(), G("cap.lua at=20,100 item=stone-brick n=400").strip(), "on br1 repeat 3m when have stone >= 200 do carry stone 50 in @19,98", "on br2 repeat 3m when have stone >= 200 do carry stone 50 in @19,100"]
    o += block("the way to production science", ["  at +5s", G("front.lua modules logistics-2 productivity-module railway production-science-pack")])
    o += block("goods for 25 crafts", [], mkx("iron-stick", 188, 2, iron_plate=1), ["  when have iron-stick >= 375", "  when research railway"], mkx("rail", 375, 12, stone=1, steel_plate=1, iron_stick=1), ["  when have rail >= 750"], GEARS(), ["  when have stone-brick >= 260"], mkx("electric-furnace", 25, 8, steel_plate=10, advanced_circuit=5, stone_brick=10), ["  when research productivity-module", "  when have advanced-circuit >= 130"], mkx("productivity-module", 25, 5, electronic_circuit=5, advanced_circuit=5),
        ["  when research production-science-pack"], mkx("production-science-pack", 25, 14, rail=30, electric_furnace=1, productivity_module=1), ["  save s21", "  when have production-science-pack >= 74", "  save s22"], GEARS(), ["  request @58,76 requester-chest automation-science-pack=40 logistic-science-pack=40 chemical-science-pack=40 production-science-pack=40", G("front.lua effect-transmission"), "  when research effect-transmission", "  save s23"])
    return o + [end, ""]
def stage24(hours, save, surface="platform-1"):      # batteries, robot frames: a dozen more robots, 150 utility packs, faster robots
    o = [l for l in stage18(hours, save, "planet-discovery-fulgora", surface) if not l.startswith("on tr") and "front.lua" not in l and "@64,55 requester-chest stone=1" not in l and "save s18" not in l]; end = o[-2]; o = o[:-2]
    o += ["on shp repeat 1m when time >= 15s do " + G("ship.lua cruise=25").strip()]
    o += [G("heatwire.lua T=700").strip(), "on hea repeat 30m when time >= 1m do " + G("heatwire.lua T=700").strip()]      # it was drawn the wrong way round at first
    o += block("utility science", ["  at +5s", G("front.lua utility-science-pack")])
    o += block("robot frames", ["  at +10s", "  request @64,55 requester-chest iron-plate=20 sulfur=20", "  when have electronic-circuit >= 250"] + GEARS() + ["  when have iron-gear-wheel >= 120"], mkx("chemical-plant", 1, 5, steel_plate=5, iron_gear_wheel=5, electronic_circuit=5, pipe=5), GEARS(), paste("batt", "ba"), ["  when built ba", "  when have battery >= 40", "  save s24"],
        mkx("flying-robot-frame", 12, 4, steel_plate=1, battery=2, electronic_circuit=3, electric_engine_unit=1), mkx("logistic-robot", 12, 2, advanced_circuit=2, flying_robot_frame=1), ["  carry logistic-robot 12 in @57,58"], GEARS(), ["  when have battery >= 100"],
        mkx("flying-robot-frame", 50, 7, steel_plate=1, battery=2, electronic_circuit=3, electric_engine_unit=1), ask(64, 55, **PARTS), ["  when research utility-science-pack", "  when have processing-unit >= 100", "  when have low-density-structure >= 150"], mkx("utility-science-pack", 50, 8, processing_unit=2, low_density_structure=3, flying_robot_frame=1), ["  save s25", "  when have utility-science-pack >= 149", "  save s26"], GEARS(),
        ["  request @58,76 requester-chest automation-science-pack=40 logistic-science-pack=40 chemical-science-pack=40 utility-science-pack=40", G("front.lua worker-robots-speed-2 worker-robots-speed-3"), "  when research worker-robots-speed-3", "  save s27"])
    return o + [end, ""]
def stage28(hours, save, surface="platform-1"):      # the round: packs made at Nauvis, Fulgora, home to Gleba with them, back to the harbour
    o = [l for l in stage18(hours, save, "planet-discovery-fulgora", surface) if not l.startswith("on tr") and "front.lua" not in l and "save s18" not in l and "@64,55 requester-chest stone=1" not in l]; end = o[-2]; o = o[:-2]
    fly = "cruise=25 fill=60 rounds=180"; voyage = lambda k, what: f"on tr{k} repeat 10s when time >= 15s do " + G(f"ship.lua trip={k} {what} {fly}").strip()
    o += ["on hea repeat 30m when time >= 1m do " + G("heatwire.lua T=700").strip(), "request @58,76 requester-chest automation-science-pack=40 logistic-science-pack=40 chemical-science-pack=40 space-science-pack=40"]
    o += [voyage(6, "go=fulgora from=nauvis packs=760 have=space-science-pack:760 mags=2200"), voyage(7, "go=gleba from=fulgora mags=0"), voyage(8, "go=nauvis from=gleba none=space-science-pack mags=600")]
    o += block("what the packs buy", ["  when have space-science-pack >= 400", "  save s28", G("front.lua landing-pad-unloading-bay"), "  when research landing-pad-unloading-bay", "  save s29"])
    return o + [end, ""]
def stage30(hours, save, surface="platform-1"):      # fifty more robots; the ship lies at Nauvis. robots=False (hold.plan): nothing but the standing rules, to see how long all of it lives unattended
    o = [l for l in stage18(hours, save, "planet-discovery-fulgora", surface) if not l.startswith("on tr") and "front.lua" not in l and "save s18" not in l and "@64,55 requester-chest stone=1" not in l]; end = o[-2]; o = o[:-2]
    o += ["on hea repeat 30m when time >= 1m do " + G("heatwire.lua T=700").strip(), "on shp repeat 1m when time >= 15s do " + G("ship.lua cruise=25").strip(), "on rob repeat 10m when have logistic-robot >= 5 do " + G("robin.lua at=70,100").strip()]
    if save != "hold": o += block("lubricant for the engines: the fuel chamber lends its hour", ["  at +5s", "  recipe @30,69 biochamber biolubricant", G("turn.lua at=30,69 dir=8"), "  when have electric-engine-unit >= 52"], FUELUP)
    if save != "hold": o += block("fifty more robots", ["  at +10s", "  request @64,55 requester-chest iron-plate=20 sulfur=20", "  when have electronic-circuit >= 250"] + GEARS() + ["  when have electric-engine-unit >= 50", "  when have battery >= 100"], mkx("flying-robot-frame", 50, 7, steel_plate=1, battery=2, electronic_circuit=3, electric_engine_unit=1), ["  when have advanced-circuit >= 100"], mkx("logistic-robot", 50, 5, advanced_circuit=2, flying_robot_frame=1), ["  carry logistic-robot 50 in @57,58"], GEARS(), ask(64, 55, **PARTS), ["  at +5m", "  save s30"])
    return o + [end, ""]
def stage31(hours, save, batches=4):      # 300 production packs in four batches, for robot capacity 2 (each batch: 750 rails, 25 furnaces, 25 modules)
    o = [l for l in stage30(hours, "hold") if not l.startswith("from ")]; end = o[-2]; o = ["from " + save] + o[:-2]
    o += [G("cap.lua at=20,98 item=stone-brick n=400").strip(), G("cap.lua at=20,100 item=stone-brick n=400").strip(), "on br1 repeat 3m when have stone >= 200 do carry stone 50 in @19,98", "on br2 repeat 3m when have stone >= 200 do carry stone 50 in @19,100", "request @58,76 requester-chest automation-science-pack=40 logistic-science-pack=40 chemical-science-pack=40 production-science-pack=40"]
    b = ["  at +10s", "  request @64,55 requester-chest iron-plate=20 sulfur=20", G("front.lua worker-robots-storage-2")]
    for k in range(batches):
        b += mkx("iron-stick", 188, 2, iron_plate=1) + ["  when have iron-stick >= 375"] + mkx("rail", 375, 7, stone=1, steel_plate=1, iron_stick=1) + ["  when have rail >= 750"] + GEARS() + ["  when have stone-brick >= 260"] + mkx("electric-furnace", 25, 5, steel_plate=10, advanced_circuit=5, stone_brick=10) + ["  when have advanced-circuit >= 130", "  when have electronic-circuit >= 150"] + mkx("productivity-module", 25, 4, electronic_circuit=5, advanced_circuit=5) + mkx("production-science-pack", 25, 7, rail=30, electric_furnace=1, productivity_module=1) + ["  when have production-science-pack >= 30", "  at +4m", f"  save s31{'abcd'[k]}"] + GEARS()
    o += block("production packs", b, ask(64, 55, **PARTS), ["  when research worker-robots-storage-2", "  save s32"])
    return o + [end, ""]
def stage12(hours, save, tech="space-platform-thruster"):      # requester chests can be made once logistic-system is in: the blue bench and the labs get theirs back; the platform keeps flying
    o = ["from " + save]
    for b in stage10(hours):
        s = str(b)
        if any(k in s for k in ("panels need", "goods for the platform", "platform's layouts")): continue
        if "packs down" in s: continue
        o += ["on hol repeat 30s when research space-platform do " + G("supply.lua hold=1").strip(), f"on sup repeat 30s when research {tech} do " + G("supply.lua bank=600").strip()] + [x for x in b if "on sup" not in x] if "on sup" in s else b
    o += ["request @60,105 requester-chest copper-plate=100 inserter=20 transport-belt=20", "request @38,46 cargo-landing-pad space-science-pack=1200"]
    o += ["on kic repeat 4m when have spoilage >= 100 do carry spoilage 50 in @1,78", "request @64,55 requester-chest stone=1"]      # the ring's starter always has spoilage; no rocket parts until the thruster is known
    o += block("chests", [], mkx("steel-chest", 4, 2, steel_plate=8), mkx("requester-chest", 4, 12, steel_chest=1, electronic_circuit=3, advanced_circuit=1), GEARS(), paste("rq2"), [G(f"front.lua {tech} physical-projectile-damage-2 worker-robots-speed-2 research-speed-1 research-speed-2"), "  save s12"])
    o += block("the engine's goods", [f"  when research {tech}", "  save s13"], ask(64, 55, electronic_circuit=100, advanced_circuit=20, iron_plate=20, sulfur=20, copper_plate=100, steel_plate=20, plastic_bar=30),
        mkx("chemical-plant", 2, 3, steel_plate=5, iron_gear_wheel=5, electronic_circuit=5, pipe=5), mkx("gun-turret", 6, 4, iron_gear_wheel=10, copper_plate=10, iron_plate=20), mkx("gun-turret", 12, 4, iron_gear_wheel=10, copper_plate=10, iron_plate=20)[:-1], mkx("thruster", 1, 3, steel_plate=10, processing_unit=10, electric_engine_unit=5), GEARS(), ["  save s14"])
    return o + [f"on rp{n} repeat 2m when research space-platform do paste out/orb{n}.fkp @0,0 ghosts on platform-1" for n in "gabc"] + [f"on rp{n} repeat 2m when research {tech} do paste out/orb{n}.fkp @0,0 ghosts on platform-1" for n in "de"] + [f"end +{int(hours * 60)}m", ""]
PASTE = [f"  o{n}: paste out/orb{n}.fkp @0,0 ghosts on platform-1" for n in "gabc"]
H10 = float(os.environ.get("H10", "14"))
B10 = os.environ.get("B10", "iron-gear-wheel >= 120,q3").split(",")
open(os.path.join(HERE, "s10b.plan"), "w").write("\n".join(stage10b(H10, *B10)))
open(os.path.join(HERE, "s10c.plan"), "w").write("\n".join(stage10c(H10, "r3")))
open(os.path.join(HERE, "s12.plan"), "w").write("\n".join(stage12(H10, os.environ.get("B12", "m2"))))
open(os.path.join(HERE, "s18.plan"), "w").write("\n".join(stage18(H10, os.environ.get("B18", "s16"))))
open(os.path.join(HERE, "s19.plan"), "w").write("\n".join(stage19(H10, os.environ.get("B19", "s18w"))))
open(os.path.join(HERE, "s21.plan"), "w").write("\n".join(stage21(H10, os.environ.get("B21", "s20"))))
open(os.path.join(HERE, "s24.plan"), "w").write("\n".join(stage24(H10, os.environ.get("B24", "s23"))))
open(os.path.join(HERE, "s28.plan"), "w").write("\n".join(stage28(H10, os.environ.get("B28", "s27x"))))
for n, b in (("s30", "s29"), ("hold", "hold")): open(os.path.join(HERE, n + ".plan"), "w").write("\n".join(stage30(H10, b)))
open(os.path.join(HERE, "s31.plan"), "w").write("\n".join(stage31(H10, os.environ.get("B31", "s30"))))
open(os.path.join(HERE, "s16.plan"), "w").write("\n".join(stage16(H10, os.environ.get("B16", "s15k"), "B16" in os.environ)))
open(os.path.join(HERE, "s15.plan"), "w").write("\n".join(stage15(H10, os.environ.get("B15", "s14b"))))
open(os.path.join(HERE, "p7.plan"), "w").write("\n".join(stage15(5, "bs15")))
open(os.path.join(HERE, "p7a.plan"), "w").write("\n".join(["from bs14"] + ground(1) + [G("bank_bench.lua").strip(), "on sup repeat 30s when time >= 10s do " + G("supply.lua").strip(), "[", "  at +6m", G("surf.lua"), "  save bs15", "]", "end +7m", ""]))
open(os.path.join(HERE, "s13.plan"), "w").write("\n".join(stage13(H10, os.environ.get("B13", "s11"))))
open(os.path.join(HERE, "s10.plan"), "w").write("\n".join(["from s9"] + sum(stage10(H10), []) + [f"end +{int(H10 * 60)}m", ""]))
H9 = float(os.environ.get("H9", "7"))
plan("s9", "s8", stage9(H9), f"{int(H9 * 60)}m")

# ---- stage 10: the platform. Each rocket is loaded by robots (lua/siloload.lua) and sent by hand (lua/rocket.lua: at most 1,000 kg)
def orbit(minutes):
    """The platform: every half minute the supply script; its layouts pasted as ghosts once the hub stands (they wait for floor and goods)."""
    o = ["[ # the platform's supply"]
    for i in range(minutes): o += ["  at +30s", G("supply.lua"), "  at +30s", G("supply.lua"), G("wireup.lua surface=platform-1"), G("collect.lua -3=carbonic+oxide 2=metallic")]
    return o + ["]"]
PASTE = [f"  o{n}: paste out/orb{n}.fkp @0,0 ghosts on platform-1" for n in "gabc"]
bench = ["from s9b", "game --file lua/unlock_bench.lua", "game --file lua/orbit_bench.lua"] + orbit(95) + ["[", "  at +5m"] + PASTE
for i in range(8): bench += ["  at +10m", G("orbit.lua" + (" map" if i % 3 == 0 else "")), "  save p%d" % i]
bench += ["]", "["] + ["  at +1m", G("orbs.lua")] * 95
open(os.path.join(HERE, "p1.plan"), "w").write("\n".join(bench + ["]", "end +95m", ""]))

open(os.path.join(HERE, "s9b.plan"), "w").write("\n".join(["from y1"] + sum(stage9b(9), []) + ["end +540m", ""]))
