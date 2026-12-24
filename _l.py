from s16_space import *
from spider import Spider
r=Run(log=False)
for n in ("s15a","s15c1"):
    r.load(n); sp=Spider(r); print(n, r.clock(), sp.hp(), {k:v for k,v in sp.trunk().items()}, r.lua("rcon.print(game.forces.enemy.get_evolution_factor('nauvis'))"))
    print({k:r.stock(k) for k in ("repair-pack","rocket","gun-turret","piercing-rounds-magazine","battery","steel-plate","construction-robot","coal","electric-engine-unit","chemical-science-pack","advanced-circuit","plastic-bar","processing-unit","iron-plate","concrete")})
    print(r.lua(open("lab/guns.lua").read())); print(r.lua(open("lab/foe.lua").read()))
    print(r.lua("local o={} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='item-request-proxy'}) do local s='' for _,q in pairs(p.item_requests) do s=s..q.name..q.count end o[#o+1]=math.floor(p.position.x)..','..math.floor(p.position.y)..' '..s end rcon.print(#o..' '..table.concat(o,'; ',1,math.min(#o,30)))"))
    print(r.lua(open("lab/nests.lua").read())[:900], r.ghosts())
