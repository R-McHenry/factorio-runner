-- reading: where platform name=P is, what it holds of the ARGS words
for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then rcon.print(p.name..' at '..tostring(p.space_location and p.space_location.name)) end end
