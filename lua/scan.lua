local s=game.surfaces.nauvis
local R=256
for x=-R,R-32,32 do for y=-R,R-32,32 do s.request_to_generate_chunks({x+16,y+16},0) end end
s.force_generate_chunk_requests()
local m=game.map_settings
print=function(t) rcon.print(t) end
print(serpent.line({e=m.enemy_evolution.time_factor,p=m.pollution.ageing,start=s.map_gen_settings.starting_area,eb=s.map_gen_settings.autoplace_controls["enemy-base"],enabled=m.enemy_expansion.enabled}))
local n={}
for _,e in pairs(s.find_entities_filtered{type={"unit-spawner","turret"},force="enemy"}) do
 local d=math.sqrt(e.position.x^2+e.position.y^2); local k=e.name; n[k]=n[k] or {n=0,min=1e9}
 n[k].n=n[k].n+1; if d<n[k].min then n[k].min=d; n[k].at=e.position end end
print(serpent.line(n))
for _,o in pairs{"iron-ore","copper-ore","coal","stone","crude-oil","uranium-ore"} do
 local b={} for _,e in pairs(s.find_entities_filtered{name=o}) do local k=math.floor(e.position.x/64)..","..math.floor(e.position.y/64); b[k]=b[k] or {0,0,1e9,1e9,-1e9,-1e9}; local q=b[k]; q[1]=q[1]+1;q[2]=q[2]+e.amount;q[3]=math.min(q[3],e.position.x);q[4]=math.min(q[4],e.position.y);q[5]=math.max(q[5],e.position.x);q[6]=math.max(q[6],e.position.y) end
 for k,q in pairs(b) do if q[1]>0 then print(o.." "..k.." cells="..q[1].." amt="..q[2].." box "..q[3]..","..q[4].." "..q[5]..","..q[6]) end end end
