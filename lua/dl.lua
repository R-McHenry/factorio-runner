local s=game.surfaces.gleba local c={} for _,t in pairs(s.find_tiles_filtered{area={{100,-60},{280,160}}}) do c[t.name]=(c[t.name] or 0)+1 end rcon.print(serpent.line(c))
