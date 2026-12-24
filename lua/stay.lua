-- a ship that could not leave stays where it is, as a station: ARGS name=N at=PLANET
for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then p.schedule={current=1,records={{station=ARGS.kv.at}}} p.paused=false rcon.print(p.name..' stays at '..ARGS.kv.at) end end
