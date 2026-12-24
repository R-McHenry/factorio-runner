-- iron ore left, 4x4 tiles a letter, with what stands on it; and drills that still have ore
local s=game.surfaces.nauvis local t,o={}, {}
local x0,y0,x1,y1=1e9,1e9,-1e9,-1e9
for _,e in pairs(s.find_entities_filtered{name="iron-ore"}) do local x,y=math.floor(e.position.x/2),math.floor(e.position.y/2)
 t[x..","..y]=(t[x..","..y] or 0)+e.amount x0=math.min(x0,x) y0=math.min(y0,y) x1=math.max(x1,x) y1=math.max(y1,y) end
o[1]="x from "..x0*2 .." y from "..y0*2
for y=y0,y1 do local r=string.format("%4d ",y*2) for x=x0,x1 do local v=t[x..","..y]
 local n=s.count_entities_filtered{area={{x*2,y*2},{x*2+2,y*2+2}},type={"mining-drill","transport-belt","electric-pole","furnace","inserter","assembling-machine","pipe","container"}}
 r=r..(v and (v<100 and "." or v<400 and "o" or "O") or " ")..(n>0 and "#" or " ") end o[#o+1]=r end
for _,d in pairs(s.find_entities_filtered{type="mining-drill",area={{x0*2-4,y0*2-4},{x1*2+6,y1*2+6}}}) do if d.status~=defines.entity_status.no_minable_resources then local a=0 for _,e in pairs(s.find_entities_filtered{name="iron-ore",position=d.position,radius=3.6}) do a=a+e.amount end o[#o+1]=d.name.." "..d.position.x..","..d.position.y.." st "..d.status.." near "..a end end
rcon.print(table.concat(o,"\n"))
