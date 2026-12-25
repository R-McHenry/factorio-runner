"""Productivity modules lay in stock by the thousand while electric furnaces were short: eight of the twelve module cells of s54 make furnaces instead."""
from cluster import *; from g import *; import mall
g=main()
m=[l.split() for l in g.lua("local s=game.surfaces.nauvis local n=0 for _,e in pairs(s.find_entities_filtered{type='assembling-machine',area={{336,30},{377,90}}}) do local r=e.get_recipe() if r and r.name=='productivity-module' and n<8 then n=n+1 rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)) end end").split('\n') if l.strip()]
for x,y in m: x,y=int(x),int(y); recipe(g,x,y,'electric-furnace'); mall.request(g,(x-3,y),{'steel-plate':40,'advanced-circuit':20,'stone-brick':40})
print(len(m),'changed')
