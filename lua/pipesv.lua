for _,e in pairs(game.surfaces.vulcanus.find_entities_filtered{name={'pipe','foundry'}}) do rcon.print(e.name..e.position.x..','..e.position.y..' '..serpent.line(e.get_fluid_contents())) end
