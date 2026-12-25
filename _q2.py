from s22_walls import *
r=Run(log=False); S=Sheet2(); S.tile("fast-inserter",39,45,8); S.tile("passive-provider-chest",39,44,bar=20); no=power.taken(r,10,10,70,60); print([k for k in S.e if set(tiles(*k))&no]); r.lay(S,"coal for the robots")
