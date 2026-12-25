"""Stage 20: Gleba. The spider folds into a rocket on Fulgora, a small solar camp is loaded at Vulcanus, and the raft lands both. Trips of the ferry go on round it. Writes gleba.plan and out/gleba_*.fkp."""
import make_ferry as MF
from make_ferry import *
from make_isle2 import Draw
SI = MF.SI
SPOT = (0, 0)
first = Draw("ga_"); rest = Draw("gb_"); robots = "use_filters=true filters=" + js([{"index": k + 1, "name": n, "quality": "normal", "comparator": "="} for k, n in enumerate(("logistic-robot", "construction-robot"))])
KIT = {"roboport": 1, "solar-panel": 34, "accumulator": 10, "substation": 4, "assembling-machine-2": 4, "inserter": 30, "requester-chest": 5, "passive-provider-chest": 6, "storage-chest": 2,
       "iron-plate": 200, "electronic-circuit": 100, "steel-plate": 100, "gun-turret": 40, "pipe": 60, "offshore-pump": 1}      # made on Fulgora: Vulcanus had run out of coal, and so of rocket fuel
POD1 = {"cargo-landing-pad": 1, "roboport": 1, "substation": 4, "inserter": 12, "solar-panel": 20, "accumulator": 4, "storage-chest": 2}
pad = Draw("gc_"); pad.put("p", "cargo-landing-pad", 0, -4, attrs=asks_attr({k: v for k, v in {**KIT, "construction-robot": 10}.items() if k not in ("cargo-landing-pad", "gun-turret", "piercing-rounds-magazine", "substation", "accumulator")}))
first.put("f", "roboport", 7, -2); first.put("f", "inserter", 4, -2, "W", robots)
for x, y in ((11, -2), (26, -2), (18, 12)): first.put("f", "substation", x, y)
for x in range(2, 34, 3):
    if x not in (26,): first.put("s", "solar-panel", x, -6); rest.put("s", "solar-panel", x, -9)
for x in (12, 15, 22, 25):
    for y in (7, 10, 13, 16): rest.put("s", "solar-panel", x, y)
for y in (7, 9, 15, 17): first.put("a", "accumulator", 18, y)
first.put("f", "storage-chest", 13, -2); first.put("f", "storage-chest", 13, -1)
g = Draw("gd_"); hub(g, "g", 20, 0, {"spoilage": 200, "iron-plate": 60, "electronic-circuit": 40, "steel-plate": 20, "stone": 100, "landfill": 5, "nutrients": 20})
for s, r, n in (("N", "nutrients-from-spoilage", 60), ("E", "landfill", 10)): arm(g, "g", 20, 0, s, r, n, machine="assembling-machine-2", item={"nutrients-from-spoilage": "nutrients"}.get(r))
P = lambda s: f"  game --file spider.lua {s}"
if __name__ == "__main__":
    for n, dr in (("gleba_first", first), ("gleba_rest", rest), ("gleba_pad", pad), ("gleba_hub", g)):
        l = dr.layout(); f = list(invariant_clash(l)); print(n, f[:3]); save(l, n)
    W = MF.legs2.split(" "); H = MF.HEAD + 14 + 4                  # W[H] is leg 19
    boxed = ",".join(f"{k}>{v}" for k, v in KIT.items())
    head = W[:H] + [W[H], W[H + 1].replace("!logistic-robot,", ""), W[H + 2], f"vulcanus:!{EM},!{WH}:nauvis",      # 19 to 22
        f"nauvis:{R},{WH}>300:fulgora", f"fulgora:{EM}>800,advanced-circuit>1800,{boxed},spidertron>1:nauvis", f"nauvis:{R}:vulcanus", f"vulcanus:!{EM},!{WH}:nauvis",      # 23 to 26: Vulcanus had no circuits left for blue packs
        f"nauvis:{R}:gleba", "gleba:!spidertron,!solar-panel,!roboport,!inserter:nauvis"]      # 27, 28
    ROB = {"logistic-robot": 20, "construction-robot": 25}
    head += [f"nauvis:{R},{WH}>200:fulgora", f"fulgora:{EM}>1000,advanced-circuit>700,low-density-structure>150,rocket-fuel>150:nauvis", f"nauvis:{R}:vulcanus", f"vulcanus:!{EM},!{WH},logistic-robot>20,construction-robot>25:nauvis",      # 29 to 32
        f"nauvis:{R}:gleba", "gleba:!logistic-robot,!construction-robot:nauvis"]      # 33, 34
    more = [w for t in ((35, 1000, 1500), (39, 1000, 1500), (43, 1000, 1500)) for w in (f"nauvis:{R},{WH}>{t[2]},&{EM}>{t[1]}:fulgora", f"fulgora:{EM}>{t[1]}" + "".join(f",{k}>{v}" for k, v in BACK.items()) + ":nauvis", f"nauvis:{R}:vulcanus", f"vulcanus:!{EM},!{WH}:nauvis")]
    cargo30 = {EM: 1000, "advanced-circuit": 700, "low-density-structure": 150, "rocket-fuel": 150}
    L = " ".join(head + more); run = lambda n, a: f"on {n} repeat 1m when stands lab >= 0 do game --file {a}"; cargo = {EM: 1000, **BACK}; cargo24 = {EM: 800, "advanced-circuit": 1800, **KIT}
    x, y = SPOT; lx, ly = x - 12, y - 2
    plan = ["# Stage 20 (written by make_gleba.py): the spider to Gleba with a small camp; the ferry goes on.", sys.argv[1] if len(sys.argv) > 1 else "from ferry_19b",
      "on cast repeat 2m when stands lab >= 0 do game --file lua/caster.lua on=vulcanus x=131.5 y=23.5 a=copper-plate b=copper-cable ra=casting-copper rb=casting-copper-cable low=1500",
      f"on legs repeat 1m when stands lab >= 0 do {L}",
      *[run(f"packs{k}", f"lua/topup.lua on=fulgora x={SI[0]} y={SI[1]} platform=raft leg={k} {kv(cargo)}") for k in (20, 36, 40, 44)],
      run("packs30", f"lua/topup.lua on=fulgora x={SI[0]} y={SI[1]} platform=raft leg=30 {kv(cargo30)}"), run("robots32", f"lua/topup.lua on=vulcanus x=108 y=26 platform=raft leg=32 {kv(ROB)}"),
      run("packs24", f"lua/topup.lua on=fulgora x={SI[0]} y={SI[1]} platform=raft leg=24 {kv(cargo24)}"),
      run("boards", f"lua/spider.lua board unit=isle-spider x={SI[0]} y={SI[1]} ship=raft aboard={','.join(f'{k}:{v}' for k, v in cargo24.items())}"), "request @-60,-88 cargo-landing-pad refined-concrete=40 on fulgora",
      "request @164,24 cargo-landing-pad space-science-pack=2000 plastic-bar=1000 sulfur=300 electromagnetic-science-pack=2000 low-density-structure=400 rocket-fuel=200 advanced-circuit=2000 stone=500 on vulcanus",
      "game --file spider.lua requests clear unit=isle-spider", "game --file spider.lua trash unrequested=yes unit=isle-spider", "game --file spider.lua go unit=isle-spider -50,-85",
      f"game --file lua/first_ground.lua planet=gleba x={x} y={y} r=7",
      run("lands", f"lua/spider.lua drop platform=raft over=gleba x={lx} y={ly} construction-robot=10"), run("steps", f"spider.lua deploy surface=gleba x={lx} y={ly} radius=8 label=gleba-spider"),
      "[ when arrived gleba-spider", P("trash unrequested=no unit=gleba-spider"), P("requests clear unit=gleba-spider"), "  at +2s", P(f"clear unit=gleba-spider x={x + 14} y={y} radius=22"), "  at +60s",
      P(f"drop platform=raft x={lx} y={ly + 1} spiders=0 " + kv(POD1)), "  at +45s", P(f"empty unit=gleba-spider x={lx} y={ly + 1} radius=8"), "  at +30s",
      "  paste out/gleba_pad.fkp @0,0 ghosts force on gleba", "  paste out/gleba_first.fkp @0,0 ghosts force on gleba", P(f"go unit=gleba-spider {x + 10},{y + 1}"), "  at +2m", "  paste out/gleba_rest.fkp @0,0 ghosts force on gleba", "  paste out/gleba_hub.fkp @0,0 ghosts force on gleba", "  save gleba_camp", "]",
      "[ at +200h", "  stop", "]", "end 20000m", ""]
    open(os.path.join(HERE, "gleba.plan"), "w").write("\n".join(plan))
    k = next(n for n, l in enumerate(plan) if l.startswith("[ when arrived gleba-spider")); keep = [l for l in plan[2:k] if not any(w in l for w in ("isle-spider", "first_ground", "steps", "lands repeat"))]
    open(os.path.join(HERE, "gleba2.plan"), "w").write("\n".join(["# Stage 21 (written by make_gleba.py): Gleba after the landing; the raft fetches robots for it.", "from gleba_29"] + keep +
        ["request @0,-4 cargo-landing-pad gun-turret=40 piercing-rounds-magazine=200 logistic-robot=20 construction-robot=25 on gleba", "[ at +200h", "  stop", "]", "end 20000m", ""]))
