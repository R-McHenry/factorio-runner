-- reading: what the generator needs of the ground (water, ore cells, what stands at the start) as text lines
local s=game.surfaces.nauvis local o={}
local A={{-120,-110},{130,110}}
local w={} for _,t in pairs(s.find_tiles_filtered{area=A,collision_mask="water_tile"}) do w[#w+1]=t.position.x..","..t.position.y end o[#o+1]="water "..table.concat(w," ")
local r={} for _,e in pairs(s.find_entities_filtered{area=A,type="resource"}) do r[e.name]=r[e.name] or {} r[e.name][#r[e.name]+1]=math.floor(e.position.x)..","..math.floor(e.position.y)..","..e.amount end
for k,v in pairs(r) do o[#o+1]=k.." "..table.concat(v," ") end
local k={} for _,e in pairs(s.find_entities_filtered{force="player"}) do if e.type~="spider-leg" and e.type~="spider-vehicle" and e.type~="character" and not e.type:find("robot") then local b=e.bounding_box k[#k+1]=e.name..","..math.floor(b.left_top.x)..","..math.floor(b.left_top.y)..","..math.ceil(b.right_bottom.x)-1 ..","..math.ceil(b.right_bottom.y)-1 end end o[#o+1]="kit "..table.concat(k," ")
local t={} for _,e in pairs(s.find_entities_filtered{area=A,type={"tree","simple-entity"}}) do t[#t+1]=e.name:sub(1,4)..","..math.floor(e.position.x)..","..math.floor(e.position.y) end o[#o+1]="nature "..table.concat(t," ")
local c={} for _,e in pairs(s.find_entities_filtered{area=A,type="cliff"}) do c[#c+1]=math.floor(e.position.x)..","..math.floor(e.position.y) end o[#o+1]="cliff "..table.concat(c," ")
rcon.print(table.concat(o,"\n"))
