local s=game.surfaces.nauvis
local function fl(e) return serpent.line(e.get_fluid_contents()) end
for _,n in pairs{'oil-refinery','pump','offshore-pump','pumpjack','chemical-plant'} do for _,e in pairs(s.find_entities_filtered{name=n}) do
 local st='' for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end
 rcon.print(n..' '..e.position.x..','..e.position.y..' '..st..' '..fl(e)) end end
for _,r in pairs(s.find_entities_filtered{name='nuclear-reactor'}) do rcon.print('reactor '..r.position.x..','..r.position.y..' T'..r.temperature..' fuel '..serpent.line(r.get_fuel_inventory().get_contents())..' burnt '..serpent.line(r.get_burnt_result_inventory().get_contents())..' left '..(r.burner.remaining_burning_fuel/1e6))
for _,e in pairs(s.find_entities_filtered{type={'inserter','container','logistic-container'},area={{r.position.x-6,r.position.y-6},{r.position.x+6,r.position.y+6}}}) do local o={e.name,e.position.x,e.position.y} if e.type=='inserter' then o[4]=e.held_stack.valid_for_read and e.held_stack.name or 'empty' else for i=1,4 do local inv=e.get_inventory(i) if inv then o[#o+1]=serpent.line(inv.get_contents()) end end end rcon.print(table.concat(o,' ')) end end
