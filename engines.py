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
