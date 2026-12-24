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
