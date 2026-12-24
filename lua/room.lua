for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name and p.hub then rcon.print(p.hub.get_inventory(1).count_empty_stacks()) end end
