-- where ghosts of lost pieces lie, by 16-cell squares; and the guards by the same squares
local g={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="entity-ghost"}) do local k=math.floor(e.position.x)..","..math.floor(e.position.y) g[#g+1]=e.ghost_name:sub(1,12).." "..k end rcon.print(table.concat(g,"; "))
