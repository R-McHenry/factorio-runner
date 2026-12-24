"""Stage 16: the raft carries a camp from Vulcanus's own silo to Fulgora: two visits to load, one landing. Writes ride.plan (from the save `discovered`)."""
from make_metal import *
A = {"cargo-landing-pad": 1, "roboport": 2, "logistic-robot": 15, "construction-robot": 10, "concrete": 60, "steel-plate": 60, "iron-gear-wheel": 150, "processing-unit": 36, "gun-turret": 1, "substation": 7, "inserter": 32, "passive-provider-chest": 18}
B = {"big-mining-drill": 3, "requester-chest": 6, "storage-chest": 2, "transport-belt": 42, "chemical-plant": 2, "assembling-machine-2": 4, "boiler": 1, "steam-engine": 2, "pipe": 25, "pipe-to-ground": 8, "solar-panel": 4, "rocket-fuel": 10, "lightning-rod": 6, "accumulator": 24}
at_town = lambda d, more: "," + ",".join(f"@{k}>{v}" for k, v in {**d, **more}.items()); gt = lambda d: ",".join(f"{k}>{v}" for k, v in d.items()); R = "firearm-magazine>2900"
legs = f"game --file lua/legs.lua platform=raft sx=108 sy=26 nauvis:{R}{at_town(A, {"rocket-fuel": 100, "low-density-structure": 150, "steel-plate": 200, "concrete": 200})}:vulcanus vulcanus:{gt(A)}:nauvis nauvis:{R}{at_town(B, {"rocket-fuel": 150, "low-density-structure": 180})}:vulcanus vulcanus:{gt({**B, 'spidertron': 1})}:nauvis nauvis:{R}:fulgora fulgora:!spidertron,!big-mining-drill,!inserter,!transport-belt,!steam-engine,!pipe,!requester-chest:nauvis"
if __name__ == "__main__":
    plan = (["# Stage 16 (written by make_ride.py): a camp for Fulgora goes up from Vulcanus in two visits of the raft, the spider last.", "from loading", "paste out/press_3000.fkp @0,0 ghosts force on platform-1      # with 1,800 she came over with 800 and had none left for the way back", "game --file lua/silo_quiet.lua on=vulcanus x=108 y=26", "game --file lua/cap.lua on=vulcanus x=74 y=93 item=rocket-fuel n=600", "game --file lua/cap.lua on=vulcanus x=116 y=40 item=low-density-structure n=500", "game --file lua/cap.lua on=vulcanus x=110 y=36 item=low-density-structure n=500",
     "game --file lua/turn.lua on=vulcanus x=113 y=41 recipe=pipe limit=400", "recipe @108,75 assembling-machine-2 logistic-robot on vulcanus", "[ at +20m", "  recipe @108,75 assembling-machine-2 construction-robot on vulcanus", "  game --file lua/turn.lua on=vulcanus x=113 y=35 recipe=iron-gear-wheel limit=300",
     "  game --file lua/turn.lua on=vulcanus x=113 y=41 recipe=solar-panel limit=4", "  at +5m", "  game --file lua/turn.lua on=vulcanus x=113 y=41 recipe=pipe limit=400", "]", "request @107,65 requester-chest iron-plate=1 on vulcanus      # it put every construction robot into the ports, 275 of them",
     "decon 90,70,90,70 on vulcanus      # the cracker of light oil: rocket fuel first",
     "on cast repeat 2m when stands lab >= 0 do game --file lua/caster.lua on=vulcanus x=131.5 y=23.5 a=copper-plate b=copper-cable ra=casting-copper rb=casting-copper-cable low=1500",
     f"on legs repeat 1m when stands lab >= 0 do {legs}",
     f"on loada repeat 1m when stands lab >= 0 do game --file lua/topup.lua on=vulcanus x=108 y=26 platform=raft leg=2 {kv(A)}",
     f"on loadb repeat 1m when stands lab >= 0 do game --file lua/topup.lua on=vulcanus x=108 y=26 platform=raft leg=4 {kv(B)}",
     f"on boards repeat 1m when done folded do game --file lua/spider.lua board x=108 y=26 ship=raft aboard={','.join(f'{k}:{v}' for k, v in B.items())}"] + [
     "[ at +30s      # new drills are cast in the town: the spider's trunk had no room for the old ones", "  request @126,30 requester-chest advanced-circuit=30 electric-engine-unit=30 electric-mining-drill=3 tungsten-carbide=60 on vulcanus",
     "  game --file lua/turn.lua on=vulcanus x=122 y=30 recipe=big-mining-drill limit=3", "]", "[ at +5s"] + tour([(104, 17)], 1) +
     ["  game --file spider.lua requests clear", "  game --file spider.lua trash unrequested=yes", "  at +12m", "  folded: game --file spider.lua list", "]", "[ at +200h", "  stop", "]", "end 20000m", ""])
    open(os.path.join(HERE, "ride.plan"), "w").write("\n".join(plan))
