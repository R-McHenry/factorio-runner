for _,n in pairs(ARGS.words) do local t=game.forces.player.technologies[n] rcon.print(n..' '..tostring(t.researched)) end
