-- what is missing or dead: ghosts (and what the store lacks for them), and machines with no grid at all
local s=game.surfaces.nauvis local o={} local net=s.find_logistic_network_by_position({20.5,40.5},"player")
for _,g in pairs(s.find_entities_filtered{name="entity-ghost"}) do local n=s.find_logistic_network_by_position(g.position,"player") o[#o+1]=string.format("GHOST %s @%g,%g have %s",g.ghost_name,g.position.x,g.position.y,n and tostring(n.get_item_count(g.ghost_name)) or "NONET") end
local names={} for k,v in pairs(defines.entity_status) do names[v]=k end local d={}
for _,e in pairs(s.find_entities_filtered{force="player"}) do if e.prototype.electric_energy_source_prototype and e.type~="generator" and not e.is_connected_to_electric_network() then local k=e.name d[k]=d[k] or {} table.insert(d[k],math.floor(e.position.x)..","..math.floor(e.position.y)) end end
for k,v in pairs(d) do o[#o+1]="NOGRID "..k.." "..#v.." "..table.concat(v," "):sub(1,140) end
local c={} for _,p in pairs(s.find_entities_filtered{type="electric-pole"}) do local i=p.electric_network_id c[i]=c[i] or {n=0,x=p.position.x,y=p.position.y} c[i].n=c[i].n+1 end for i,v in pairs(c) do o[#o+1]="grid "..i.." poles "..v.n.." e.g. "..v.x..","..v.y end
rcon.print(table.concat(o,"\n"))
