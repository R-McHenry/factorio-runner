local s,f=game.surfaces.nauvis,game.forces.player
local o={string.format('t %.1fm',game.tick/3600)}
local gh={} for _,e in pairs(s.find_entities_filtered{type='entity-ghost'}) do gh[e.ghost_name]=(gh[e.ghost_name] or 0)+1 end o[#o+1]='ghosts '..serpent.line(gh)
local st={} local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
for _,e in pairs(s.find_entities_filtered{force=f,type={'assembling-machine','furnace','mining-drill','lab','reactor','boiler','generator','offshore-pump','rocket-silo','inserter','roboport'}}) do if e.type~='inserter' then local k=e.name..':'..(names[e.status] or '?') st[k]=(st[k] or 0)+1 end end
o[#o+1]='status '..serpent.line(st)
for i,n in pairs(f.logistic_networks.nauvis or {}) do local c={} for _,it in pairs(n.get_contents()) do c[#c+1]=it.name..' '..it.count end
 o[#o+1]=string.format('net%d ports %d con %d/%d log %d/%d: ',i,#n.cells,n.available_construction_robots,n.all_construction_robots,n.available_logistic_robots,n.all_logistic_robots)..table.concat(c,', ') end
for _,e in pairs(s.find_entities_filtered{name='spidertron'}) do local c={} for _,it in pairs(e.get_inventory(defines.inventory.spider_trunk).get_contents()) do c[#c+1]=it.name..' '..it.count end o[#o+1]='spider '..math.floor(e.position.x)..','..math.floor(e.position.y)..' '..table.concat(c,', ') end
local r=s.find_entities_filtered{name='nuclear-reactor'}[1] if r then o[#o+1]='reactor '..r.temperature end
o[#o+1]='research '..(f.current_research and f.current_research.name..' '..f.research_progress or 'none')
local p=f.get_item_production_statistics(s) local c={} for k,v in pairs(p.input_counts) do c[#c+1]=k..' '..v end o[#o+1]='made '..table.concat(c,', ')
rcon.print(table.concat(o,'\n'))
do local t={} for _,g in pairs(s.find_entities_filtered{type='entity-ghost'}) do if #t<12 then t[#t+1]=g.ghost_name..'@'..math.floor(g.position.x)..','..math.floor(g.position.y) end end rcon.print('ghosts at '..table.concat(t,' ')) end
