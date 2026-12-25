-- the ship's middle collector ordered down; the hub takes it and what it holds. ARGS x
for _, p in pairs(game.forces.player.platforms) do if p.name == (ARGS.kv.name or "ship") then for _, e in pairs(p.surface.find_entities_filtered{type = "asteroid-collector"}) do if e.position.x == -15.5 then rcon.print(tostring(e.order_deconstruction("player"))) end end end end
