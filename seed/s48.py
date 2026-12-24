"""The fire ring in legal lengths: pipes joined through turrets are one pipeline, and past 320 cells across nothing flows any more (the refineries stood still too).
Three pumps drive it round from the city's wells: east along the north edge, down the east edge, west along the south edge; the seed's old end is cut off at (118,100)."""
from cluster import *; from g import *; import sys, json
PUMPS=[(405,-99.5,E),(626.5,180,S),(329,404.5,W)]
g=main()
print(g.lua("""local s=game.surfaces.nauvis for _,p in pairs(helpers.json_to_table('%s')) do local n=0 for _,e in pairs(s.find_entities_filtered{position={p[1],p[2]},radius=1.4,force='player'}) do if e.name=='flamethrower-turret' or e.name=='pipe' and math.abs(e.position.x-p[1])+math.abs(e.position.y-p[2])<.8 then e.order_deconstruction('player') n=n+1 elseif e.name=='entity-ghost' and e.ghost_name~='pump' then e.destroy() end end
 local g=s.create_entity{name='entity-ghost',inner_name='pump',position={p[1],p[2]},direction=p[3],force='player'} rcon.print(p[1]..','..p[2]..' taken '..n..' ghost '..tostring(g~=nil)) end
 local e=s.find_entities_filtered{name='pipe',position={118.5,100.5}}[1] if e then e.order_deconstruction('player') rcon.print('cut') end"""%json.dumps(PUMPS)))
