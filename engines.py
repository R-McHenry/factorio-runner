"""engines.py: benches turned to other things while the base runs. The hands to lay again after `decon` of the old ones and `recipe`:
engines: the pipe bench's south machine makes engine units. chests: the pole bench's north and west machines make steel and provider chests"""
from b import *
s = Site(); f = s.layer("engines")
f.add("inserter", -2, 19, "N"); f.add("inserter", 0, 21, "W", **below("engine-unit", 200)); f.write()
s = Site(); f = s.layer("chests")
f.add("inserter", -14, -3, "S"); f.add("inserter", -16, -5, "E", **below("steel-chest", 10))
f.add("inserter", -15, -2, "E"); f.add("inserter", -17, -4, "S", **below("passive-provider-chest", 20)); f.write()
# drills: the same north machine, once twenty provider chests are made
s = Site(); f = s.layer("drills")
f.add("inserter", -14, -3, "S"); f.add("inserter", -16, -5, "E", **below("electric-mining-drill", 20)); f.write()
# bigdrill: the structure foundry beside the silo casts big mining drills for a while: its chest and hand take the parts too. `recipe @-4,-47 big-mining-drill`; back with silo.fkp and the old recipe
s = Site(); f = s.layer("bigdrill"); P = {"advanced-circuit": 40, "electric-engine-unit": 40, "tungsten-carbide": 80, "electric-mining-drill": 4}
f.add("requester-chest", 0, -49, **requests({"processing-unit": 20, "rocket-fuel": 20, "plastic-bar": 60, "low-density-structure": 20, **P}))
f.add("inserter", -1, -49, "E", **filters(["plastic-bar", "advanced-circuit", "electric-engine-unit", "tungsten-carbide", "electric-mining-drill"]))
f.add("fast-inserter", -3, -50, "S", **filters(["low-density-structure"])); f.write()
# robots: the space bench's turret machine makes construction robots after the demolishers took ours. `recipe @-25,8 assembling-machine-2 construction-robot`
s = Site(); f = s.layer("robots")
f.quad(-22, 8, {"N": ("asteroid-collector", 3), "E": ("space-platform-foundation", 600), "S": ("crusher", 2), "W": ("construction-robot", 60)},
       {"steel-plate": 100, "processing-unit": 20, "electric-engine-unit": 20, "copper-cable": 100, "low-density-structure": 40, "electronic-circuit": 40, "flying-robot-frame": 20, "iron-plate": 60}, asm="assembling-machine-2"); f.write()
# sticks: the pole bench's north machine (drills) makes iron sticks for the poles. `recipe @-14,-5 assembling-machine-2 iron-stick`
s = Site(); f = s.layer("sticks")
f.add("inserter", -14, -3, "S"); f.add("inserter", -16, -5, "E", **below("iron-stick", 300)); f.write()
# requesters: the pole bench's west machine makes requester chests. `recipe @-17,-2 assembling-machine-2 requester-chest`
s = Site(); f = s.layer("requesters")
f.add("inserter", -17, -4, "S", **below("requester-chest", 12)); f.write()
# labs: the asm bench's east machine (repair packs) makes labs for a while. `recipe @1,18 assembling-machine-1 lab`
s = Site(); f = s.layer("labs")
f.quad(-2, 18, {"N": ("pipe", 200), "E": ("lab", 14), "S": ("assembling-machine-2", 20), "W": ("roboport", 3)},
       {"iron-plate": 100, "steel-plate": 90, "iron-gear-wheel": 90, "electronic-circuit": 50, "advanced-circuit": 90, "pipe": 30, "assembling-machine-1": 6, "transport-belt": 20}, asm="assembling-machine-1", chest=("passive-provider-chest", "storage-chest"))
f.write()
# carriers: the robots' bench makes logistic robots, straight into the port behind it. `recipe @-25,8 assembling-machine-2 logistic-robot`
s = Site(); f = s.layer("carriers")
f.quad(-22, 8, {"N": ("asteroid-collector", 3), "E": ("space-platform-foundation", 600), "S": ("crusher", 2), "W": ("logistic-robot", 60)},
       {"steel-plate": 100, "processing-unit": 20, "electric-engine-unit": 20, "copper-cable": 100, "low-density-structure": 40, "electronic-circuit": 40, "flying-robot-frame": 20, "iron-plate": 60, "advanced-circuit": 40}, asm="assembling-machine-2")
f.add("inserter", -25, 4, "S", **filters(["logistic-robot"])); f.write()
# arms: the space bench's west machine back to gun turrets, many. `recipe @-25,8 assembling-machine-2 gun-turret`
s = Site(); f = s.layer("arms")
f.quad(-22, 8, {"N": ("asteroid-collector", 4), "E": ("space-platform-foundation", 900), "S": ("crusher", 3), "W": ("gun-turret", 150)},
       {"steel-plate": 100, "processing-unit": 20, "electric-engine-unit": 20, "copper-cable": 100, "low-density-structure": 40, "iron-plate": 200, "copper-plate": 100, "iron-gear-wheel": 100}, asm="assembling-machine-2"); f.write()
# packs: its south machine (crushers) makes starter packs, two in hand. `recipe @-22,11 assembling-machine-2 space-platform-starter-pack`
s = Site(); f = s.layer("packs")
f.quad(-22, 8, {"N": ("asteroid-collector", 4), "E": ("space-platform-foundation", 900), "S": ("space-platform-starter-pack", 2), "W": ("gun-turret", 150)},
       {"steel-plate": 100, "processing-unit": 20, "electric-engine-unit": 20, "copper-cable": 100, "low-density-structure": 40, "iron-plate": 200, "copper-plate": 100, "iron-gear-wheel": 100, "space-platform-foundation": 60}, asm="assembling-machine-2"); f.write()
# boot: the parts bench makes plain assemblers (north) and pipes (west; first eight steel chests), what every new bench begins with. `recipe @-2,15 assembling-machine-1 assembling-machine-1`, `recipe @-5,18 assembling-machine-1 pipe`
s = Site(); f = s.layer("boot")
f.quad(-2, 18, {"N": ("assembling-machine-1", 8), "E": ("repair-pack", 80), "S": ("assembling-machine-2", 10), "W": ("pipe", 300)},
       {"iron-plate": 100, "steel-plate": 90, "iron-gear-wheel": 90, "electronic-circuit": 80, "assembling-machine-1": 6}, asm="assembling-machine-1", chest=("passive-provider-chest", "storage-chest"))
f.write()
# providers: the pole bench's west machine makes provider chests. `recipe @-17,-2 assembling-machine-2 passive-provider-chest`
s = Site(); f = s.layer("providers"); f.add("inserter", -17, -4, "S", **below("passive-provider-chest", 12)); f.write()
# modules: the production bench's east machine (electric furnaces, ten in store) makes productivity modules too. `recipe @-20,-5 assembling-machine-2 productivity-module`; back with prod.fkp and the old recipe
s = Site(); f = s.layer("modules")
f.quad(-23, -5, {"N": ("rail", 300), "E": ("productivity-module", 40), "S": ("productivity-module", 40), "W": ("production-science-pack", 200)}, {"stone": 50, "steel-plate": 60, "iron-stick": 50, "advanced-circuit": 40, "stone-brick": 40, "electronic-circuit": 40, "rail": 60, "electric-furnace": 4, "productivity-module": 4}, asm="assembling-machine-2"); f.write()

# speeds: the second production block's west machine makes speed modules for the melters. `recipe @-44,-8 assembling-machine-2 speed-module`
s = Site(); f = s.layer("speeds"); f.add("inserter", -44, -10, "S", **below("speed-module", 16)); f.write()
