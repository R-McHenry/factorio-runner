local s=game.surfaces.nauvis local w=ARGS.words
for _,e in pairs(s.find_entities_filtered{type={'pipe','pipe-to-ground'},area={{tonumber(w[1]),tonumber(w[2])},{tonumber(w[3]),tonumber(w[4])}}}) do rcon.print(math.floor(e.position.x)..','..math.floor(e.position.y)..' '..e.name..' '..e.direction..' '..serpent.line(e.get_fluid_contents())) end
