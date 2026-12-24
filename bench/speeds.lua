for _,p in pairs(game.forces.player.platforms) do local h=p.surface.find_entities_filtered{name="thruster"}[1] 
rcon.print(p.name.." speed "..string.format("%.1f",p.speed*60).." km/s d "..tostring(p.distance).." w "..p.weight.." fuel "..(h and serpent.line(h.get_fluid_contents()) or "-")) end
