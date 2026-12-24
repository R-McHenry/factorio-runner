-- gives a platform up, as the platforms screen's delete button does: ARGS name=P
for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then p.destroy(1) rcon.print(p.name..' is given up') end end
