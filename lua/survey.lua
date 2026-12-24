local s=game.surfaces.nauvis
local R=12
for cx=-R,R do for cy=-R,R do s.request_to_generate_chunks({cx*32+16,cy*32+16},0) end end
s.force_generate_chunk_requests()
local out={}
for _,n in pairs{"iron-ore","copper-ore","coal","stone","uranium-ore","crude-oil"} do
 local g={}
 for _,e in pairs(s.find_entities_filtered{name=n}) do local k=math.floor(e.position.x/32)..","..math.floor(e.position.y/32); g[k]=g[k] or {0,0,1e9,1e9,-1e9,-1e9}; local q=g[k]; q[1]=q[1]+1; q[2]=q[2]+e.amount; q[3]=math.min(q[3],e.position.x);q[4]=math.min(q[4],e.position.y);q[5]=math.max(q[5],e.position.x);q[6]=math.max(q[6],e.position.y) end
 for k,q in pairs(g) do out[#out+1]=n.." "..k.." n="..q[1].." amt="..q[2].." box "..q[3]..","..q[4].." "..q[5]..","..q[6] end
end
local g={}
for _,e in pairs(s.find_entities_filtered{force="enemy"}) do local k=e.name.." "..math.floor(e.position.x/32)*32 ..","..math.floor(e.position.y/32)*32; g[k]=(g[k] or 0)+1 end
for k,v in pairs(g) do if not k:find("biter") and not k:find("spitter ") then out[#out+1]=k.." x"..v end end
table.sort(out)
rcon.print(table.concat(out,"\n"))
