for _,w in ipairs(ARGS.words) do local t=game.forces.player.technologies[w] rcon.print(w..' '..tostring(t.researched)..' '..string.format('%.0f%%',100*(t.saved_progress or 0))) end
