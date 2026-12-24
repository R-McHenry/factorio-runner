local P for _,q in pairs(game.forces.player.platforms) do P=q end local o={} local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
for _,a in pairs(P.surface.find_entities_filtered{type={'assembling-machine','crusher','furnace','asteroid-collector','inserter'}}) do local t=a.name:sub(1,9)..a.position.x..','..a.position.y..' '..N[a.status]
 if a.type=='inserter' then local f={} for i=1,2 do local x=a.get_filter(i) f[#f+1]=x and (type(x.name)=='string' and x.name or x.name.name) or '-' end t=t..' '..table.concat(f,'/')..' uf '..tostring(a.use_filters)..' from '..(a.pickup_target and a.pickup_target.name or '-')..' to '..(a.drop_target and a.drop_target.name or '-')..' hand '..(a.held_stack.valid_for_read and a.held_stack.name or '-')
 elseif a.type~='asteroid-collector' then local rr=a.get_recipe() t=t..' '..(rr and rr.name or 'norecipe') for i=1,4 do local v=a.get_inventory(i) if v then t=t..' '..serpent.line(v.get_contents()) end end end o[#o+1]=t end
o[#o+1]='space '..serpent.line(game.forces.player.get_item_production_statistics(P.surface).input_counts)
o[#o+1]='energy '..P.surface.find_entities_filtered{type='solar-panel'}[1].status
rcon.print(table.concat(o,'\n'))
