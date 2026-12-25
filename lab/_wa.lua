local s=game.surfaces[1]
for _,e in pairs(s.find_entities_filtered{type={"logistic-container","container"},area={{-160,62},{-30,95}}}) do rcon.print(e.name.." "..e.position.x..","..e.position.y.." "..serpent.line(e.get_inventory(1).get_contents()[1] or {})) end
