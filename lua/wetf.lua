-- the fluids of a surface: every pump, chemical plant and pipe segment with what it holds. ARGS SURFACE
local s=game.surfaces[ARGS.words[1]]
for _,e in pairs(s.find_entities_filtered{type={"offshore-pump","pipe-to-ground","pipe","assembling-machine","storage-tank"},force="player"}) do
 local n=#e.fluidbox local t={} for i=1,n do local f=e.fluidbox[i] t[#t+1]=(f and (f.name.." "..math.floor(f.amount)) or "-") end
 if n>0 and (e.type=="offshore-pump" or e.type=="assembling-machine") then rcon.print(e.name.." "..e.position.x..","..e.position.y.." d"..e.direction.." "..table.concat(t," | ")) end end
local c={} for _,e in pairs(s.find_entities_filtered{type={"pipe","pipe-to-ground"},force="player"}) do local f=e.fluidbox[1] local id=e.fluidbox.get_fluid_segment_id(1) local k=(id or 0).." "..(f and f.name or "-") c[k]=c[k] or {0,e.position.x,e.position.y,e.position.x,e.position.y,f and f.amount or 0} local q=c[k] q[1]=q[1]+1 q[2]=math.min(q[2],e.position.x) q[3]=math.min(q[3],e.position.y) q[4]=math.max(q[4],e.position.x) q[5]=math.max(q[5],e.position.y) end
for k,q in pairs(c) do rcon.print("seg "..k.." "..serpent.line(q)) end
for _,e in pairs(s.find_entities_filtered{name="entity-ghost",force="player"}) do if e.ghost_name:find("pipe") or e.ghost_name:find("pump") then rcon.print("ghost "..e.ghost_name.." "..e.position.x..","..e.position.y) end end
