"""Stage 19: the raft as a ferry: white packs pressed over Nauvis, electromagnetic packs from Fulgora's own silo, both to the labs on Vulcanus, robots back. Writes ferry.plan (from the save `silo_fulgora`: storage.leg stands at 15)."""
from make_port import *
import make_port
WORDS = make_port.legs.split(" ")
HEAD = [k for k, w in enumerate(WORDS) if w.startswith("nauvis:")][0]; old14 = WORDS[HEAD:HEAD + 14]; EM, WH = "electromagnetic-science-pack", "space-science-pack"
LOADS = {18: {"logistic-robot": 40}, 22: {"logistic-robot": 40}}      # what goes back to Fulgora
def trip(leg, em, white):
    more = "".join(f",{k}>{v}" for k, v in LOADS.get(leg + 3, {}).items()); away = "".join(f"!{k}," for k in LOADS.get(leg - 1, {}))
    return [f"nauvis:{R},{WH}>{white},&{EM}>{em},&rocket-silo-ready>0:fulgora", f"fulgora:{away}{EM}>{em}:nauvis", f"nauvis:{R}:vulcanus", f"vulcanus:!{EM},!{WH}{more}:nauvis"]
TRIPS = [(15, 500, 1000), (19, 1000, 1500), (23, 1000, 1500), (27, 1000, 1500), (31, 1000, 1500)]
legs2 = " ".join(WORDS[:HEAD] + old14 + [w for t in TRIPS for w in trip(*t)])
if __name__ == "__main__":
    run = lambda n, a: f"on {n} repeat 1m when stands lab >= 0 do game --file {a}"
    plan = ["# Stage 19 (written by make_ferry.py): the raft as a ferry for white and electromagnetic packs.", "from silo_fulgora",
      "on cast repeat 2m when stands lab >= 0 do game --file lua/caster.lua on=vulcanus x=131.5 y=23.5 a=copper-plate b=copper-cable ra=casting-copper rb=casting-copper-cable low=1500",
      f"on legs repeat 1m when stands lab >= 0 do {legs2}",
      *[run(f"packs{t[0]}", f"lua/topup.lua on=fulgora x={SI[0]} y={SI[1]} platform=raft leg={t[0] + 1} {EM}={t[1]}") for t in TRIPS],
      *[run(f"load{k}", f"lua/topup.lua on=vulcanus x=108 y=26 platform=raft leg={k} {kv(v)}") for k, v in LOADS.items()],
      "request @-60,-88 cargo-landing-pad logistic-robot=40 on fulgora", "[ at +200h", "  stop", "]", "end 20000m", ""]
    open(os.path.join(HERE, "ferry.plan"), "w").write("\n".join(plan))
