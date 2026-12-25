for _,p in pairs(game.forces.player.platforms) do local s=p.schedule rcon.print(p.name..' st '..p.state..' paused '..tostring(p.paused)..' '..serpent.line(s)) end
