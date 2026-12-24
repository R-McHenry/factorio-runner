"""What a drawing says should stand and does not: lab/missing.py town1|town2"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from town2 import *
r = Run(log=False); S = whole() if sys.argv[1] == "town1" else whole2()[0]
have = {(a, b, c) for a, b, c in r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player'}) do o[#o+1]={e.name,e.position.x,e.position.y} end return o")}
print(sorted(k for k in S.e if k[:3] not in have))
