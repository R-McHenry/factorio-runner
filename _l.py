from s16_space import *
from spider import Spider
r=Run(log=False); r.load("s15c"); sp=Spider(r); print(r.clock(), sp.hp(), sp.at(), sp.trunk())
print(r.lua(open("lab/_f.lua").read()) if 0 else {k:r.stock(k) for k in ("repair-pack","rocket","gun-turret","piercing-rounds-magazine","battery","steel-plate","construction-robot","stone-wall","grenade")})
print(r.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={'unit-spawner','turret'},force='enemy',position={100,0},radius=220}) do o[#o+1]=(e.type=='turret' and 'w' or 's')..math.floor(e.position.x)..','..math.floor(e.position.y) end rcon.print(table.concat(o,' '))"))
print(r.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='logistic-container',force='player'}) do local n=e.get_inventory(1).get_item_count('rocket') if n>0 then o[#o+1]=e.name..e.position.x..','..e.position.y..'='..n end end rcon.print(table.concat(o,' '))"))
print(r.lua(open("lab/guns.lua").read())); print(r.lua(open("lab/bots.lua").read()))
