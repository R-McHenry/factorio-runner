local s=game.surfaces[1]
for _,e in pairs(s.find_entities_filtered{type={"container","logistic-container","inserter","transport-belt","underground-belt","splitter","electric-pole"},area={{98,28},{132,42}}}) do rcon.print(e.name.." "..e.position.x..","..e.position.y.." d"..e.direction.." "..(e.type:find("container") and serpent.line(e.get_inventory(1).get_contents()) or "")) end
