-- who still asks for steel, and what the assemblers using it make
local s=game.surfaces.nauvis local o={}
for _,c in pairs(s.find_entities_filtered{name="requester-chest"}) do local p=c.get_requester_point() local w=0
 for _,q in pairs(p.sections) do for _,f in pairs(q.filters) do if f.value and f.value.name=="steel-plate" then w=w+(f.min or 0) end end end
 if w>0 then o[#o+1]=c.position.x..","..c.position.y.." wants "..w.." has "..c.get_item_count("steel-plate") end end
for _,m in pairs(s.find_entities_filtered{type="assembling-machine"}) do local r=m.get_recipe() if r then for _,i in pairs(r.ingredients) do if i.name=="steel-plate" then o[#o+1]=r.name.." @"..m.position.x..","..m.position.y.." st "..m.status.." done "..m.products_finished end end end end
for _,n in pairs(s.find_entities_filtered{type="entity-ghost"}) do o[#o+1]="ghost "..n.ghost_name.." "..n.position.x..","..n.position.y end
rcon.print(table.concat(o,"\n"))
