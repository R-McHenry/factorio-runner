"""Stage 18: a silo on Fulgora's little island and the raft as a ferry for its science. Writes port.plan (from the save `plants_stand`) and out/port.fkp.
The silo takes the place of the hub's west arm. Electric engines, rocket fuel and low-density structure come once from Vulcanus; all else is scrap."""
from make_isle3 import *
import make_ride
SI = (-48, -76); d = Draw("po_")
d.put("s", "rocket-silo", *SI, attrs="recipe=rocket-part use_transitional_requests=false")
for y, (i, n) in zip((-76, -75, -74), {"low-density-structure": 60, "processing-unit": 60, "rocket-fuel": 40}.items()): d.put("s", "requester-chest", -42, y, attrs=asks_attr({i: n})); d.put("s", "inserter", -43, y, "E")
d.put("s", "substation", -42, -72)
D = {"electric-engine-unit": 200, "low-density-structure": 150, "rocket-fuel": 100}
old = make_ride.legs; R = make_ride.R; gt = make_ride.gt
def ferry(n, k): return f" nauvis:{R},&electromagnetic-science-pack>{n},&rocket-silo-ready>0:fulgora fulgora:electromagnetic-science-pack>{k}:nauvis nauvis:{R}:vulcanus vulcanus:!electromagnetic-science-pack:nauvis"
legs = old + f" nauvis:{R},@electric-engine-unit>200,@low-density-structure>300,@rocket-fuel>250,@processing-unit>200:vulcanus vulcanus:{gt(D)}:nauvis nauvis:{R}:fulgora fulgora:!electric-engine-unit,!low-density-structure,!rocket-fuel:nauvis" + ferry(500, 490) + ferry(1000, 990) + ferry(1000, 990)
if __name__ == "__main__":
    V.on_vulcanus(); isle.ROCKS = frozenset(); l = d.layout(); save(l, "port")
    if f := list(invariant_clash(l)): print("CLASH", f[:4])
    T = "game --file lua/turn.lua on=fulgora"; run = lambda n, t, a: f"on {n} repeat 1m when stands lab >= 0 do game --file {a}"
    plan = ["# Stage 18 (written by make_port.py): Fulgora's silo, and the ferry for its science.", "from plants_stand",
      "on cast repeat 2m when stands lab >= 0 do game --file lua/caster.lua on=vulcanus x=131.5 y=23.5 a=copper-plate b=copper-cable ra=casting-copper rb=casting-copper-cable low=1500",
      f"on legs repeat 1m when stands lab >= 0 do {legs}",
      run("loadd", 1, f"lua/topup.lua on=vulcanus x=108 y=26 platform=raft leg=12 {kv(D)}"),
      *[run(f"packs{k}", 1, f"lua/topup.lua on=fulgora x={SI[0]} y={SI[1]} platform=raft leg={leg} electromagnetic-science-pack={n}") for k, (leg, n) in enumerate(((16, 500), (20, 1000), (24, 1000)))],
      "port: paste out/port.fkp @0,0 ghosts force on fulgora", f"{T} x=-42 y=-84 recipe=rocket-silo limit=1",
      "request @-42,-81 requester-chest iron-plate=60 battery=40 steel-plate=1000 concrete=1000 pipe=100 processing-unit=250 electric-engine-unit=200 refined-concrete=50 holmium-plate=150 on fulgora",
      "request @-60,-88 cargo-landing-pad electric-engine-unit=200 low-density-structure=300 rocket-fuel=200 refined-concrete=40 on fulgora",
      "[ when built port", "  game --file lua/silo_quiet.lua on=fulgora x=%d y=%d" % SI, "  game --file lua/wire.lua on=fulgora a=-42,-72 b=-35,-86      # a pole pasted alone comes without wire", "  save port_stands", "]", "[ at +200h", "  stop", "]", "end 20000m", ""]
    open(os.path.join(HERE, "port.plan"), "w").write("\n".join(plan))
