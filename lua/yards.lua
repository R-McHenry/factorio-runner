-- the yard cells: maker, made so far, status, and its request chest: on or off and what it lacks
local s=game.surfaces.nauvis local st={} for k,v in pairs(defines.entity_status) do st[v]=k end
for _,e in pairs(s.find_entities_filtered{type='assembling-machine',area={{-40,85},{20,140}}}) do local r=e.get_recipe() local t={}
 for _,c in pairs(s.find_entities_filtered{name='requester-chest',area={{e.position.x-1.6,e.position.y},{e.position.x+1.6,e.position.y+6}}}) do local inv=c.get_inventory(1) for _,q in pairs(c.get_logistic_sections().sections) do t[#t+1]=c.position.x..','..c.position.y..(q.active and ' on' or ' off') for _,f in pairs(q.filters) do if f.value then local h=inv.get_item_count(f.value.name) if h<f.min then t[#t+1]=f.value.name..' '..h..'/'..f.min end end end end end
 rcon.print(math.floor(e.position.x)..','..math.floor(e.position.y)..' '..(r and r.name or '-')..' made '..e.products_finished..' '..(st[e.status] or '?')..' | '..table.concat(t,'; ')) end
