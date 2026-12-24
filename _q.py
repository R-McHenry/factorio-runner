from s19_power import *
r=Run(log=False)
for n in ("s19f","s20a"):
    r.load(n); print(n, r.clock(), {k:r.stock(k) for k in ("iron-plate","copper-plate","steel-plate","electronic-circuit","advanced-circuit","rocket","piercing-rounds-magazine","laser-turret","gun-turret","low-density-structure","processing-unit","requester-chest","construction-robot","repair-pack","engine-unit")}); sp=Spider(r); print(sp.at(), sp.hp(), dict(sp.trunk())); 
    print(r.lua("local S=game.surfaces.nauvis local function c(n,a) return S.count_entities_filtered{name=n,force='player',area=a} end local A={{240,-80},{330,-30}} rcon.print('mine drills '..c('electric-mining-drill',A)..' guns '..c('gun-turret',A)..' lasers '..c('laser-turret')..' allguns '..c('gun-turret')..' foes near mine '..S.count_entities_filtered{type='unit',force='enemy',position={285,-55},radius=90})")); print(r.lua(open("lab/_h.lua").read()))
