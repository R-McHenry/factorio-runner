-- at.lua x0 y0 x1 y1 : every entity there with status, contents and energy
local w=ARGS.words local s=game.surfaces[1] local sn={} for k,v in pairs(defines.entity_status) do sn[v]=k end
local o={} for _,e in pairs(s.find_entities_filtered{area={{tonumber(w[1]),tonumber(w[2])},{tonumber(w[3]),tonumber(w[4])}}}) do if e.type~="resource" and e.type~="tree" and e.type~="simple-entity" then
 local t={} if e.type=="transport-belt" or e.type=="underground-belt" then for l=1,2 do for _,c in pairs(e.get_transport_line(l).get_contents()) do t[#t+1]="L"..l..c.name..c.count end end
 else for i=1,(e.get_max_inventory_index() or 0) do local v=e.get_inventory(i) if v then for _,c in pairs(v.get_contents()) do t[#t+1]=c.name..":"..c.count end end end end
 o[#o+1]=(e.type=="entity-ghost" and "GHOST "..e.ghost_name or e.name).." "..e.position.x..","..e.position.y.." d"..e.direction.." "..(sn[e.status] or "").." "..table.concat(t," ") end end
rcon.print(table.concat(o,"\n"))
