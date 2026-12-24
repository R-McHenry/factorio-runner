local s=game.surfaces.nauvis local w=ARGS.words
for _,e in pairs(s.find_entities_filtered{area={{tonumber(w[1]),tonumber(w[2])},{tonumber(w[3]),tonumber(w[4])}}}) do if e.force.name=='player' and not e.type:find('belt') and not e.type:find('pole') then
 local st='' for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end local o={e.name=='entity-ghost' and 'GHOST '..e.ghost_name or e.name,math.floor(e.position.x)..','..math.floor(e.position.y),st}
 if e.type=='assembling-machine' then o[#o+1]=e.get_recipe() and e.get_recipe().name or '-' end
 if e.type=='inserter' then o[#o+1]=e.held_stack.valid_for_read and e.held_stack.name or 'empty' end
 if e.type:find('container') then for _,it in pairs(e.get_inventory(1).get_contents()) do o[#o+1]=it.name..' '..it.count end end
 rcon.print(table.concat(o,' | ')) end end
