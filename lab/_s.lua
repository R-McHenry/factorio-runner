local s=game.surfaces.nauvis local o={} local A={{195,-110},{345,75}}
for _,e in pairs(s.find_entities_filtered{type='entity-ghost',area=A}) do local n=e.ghost_name if n=='pipe' or n=='pipe-to-ground' or n=='medium-electric-pole' or n=='flamethrower-turret' or n=='roboport' or n=='big-electric-pole' then o[#o+1]=n:sub(1,9)..e.position.x..','..e.position.y end end
o[#o+1]='\nPIPES' for _,e in pairs(s.find_entities_filtered{name={'pipe','pipe-to-ground'},area={{210,-80},{330,-35}}}) do o[#o+1]=math.floor(e.position.x)..','..math.floor(e.position.y)..'='..math.floor(e.get_fluid_count()) end
local u=0 for _,e in pairs(s.find_entities_filtered{force='player',name='roboport',area=A}) do o[#o+1]='\nport'..e.position.x..','..e.position.y..' con '..e.logistic_cell.logistic_network.all_construction_robots..' net '..e.logistic_cell.logistic_network.network_id..' hp'..e.health end
rcon.print(table.concat(o,' '))
