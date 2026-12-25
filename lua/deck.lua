-- a platform's floor: laid and still to lay, and what its hub waits for. name=
for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then local s=p.surface rcon.print(s.name..' floor '..#s.find_tiles_filtered{name='space-platform-foundation'}..' to lay '..#s.find_entities_filtered{type='tile-ghost'}..' ghosts '..#s.find_entities_filtered{type='entity-ghost'}) end end
