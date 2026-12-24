local s=game.surfaces.nauvis
for _,e in pairs(s.find_entities_filtered{type='entity-ghost'}) do
 local n={} for _,x in pairs(s.find_entities_filtered{position=e.position,radius=1.2}) do n[#n+1]=x.name..'('..x.type..')' end
 rcon.print(e.ghost_name..' '..e.position.x..','..e.position.y..' net '..tostring(s.find_logistic_network_by_position(e.position,'player') and s.find_logistic_network_by_position(e.position,'player').network_id)..' con '..#s.find_logistic_networks_by_construction_area(e.position,'player')..' near '..table.concat(n,' ')..' tile '..s.get_tile(e.position.x,e.position.y).name) end
