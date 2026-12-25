-- the middle collector as a ghost, metal only (a player's click). ARGS x
for _, p in pairs(game.forces.player.platforms) do if p.name == (ARGS.kv.name or "ship") then local s = p.surface
 local st = game.create_inventory(1) st.insert("blueprint") local b = st[1] b.set_blueprint_entities{{entity_number = 1, name = "asteroid-collector", position = {0.5, 0.5}, direction = 0, ["chunk-filter"] = {{index = 1, name = "metallic-asteroid-chunk"}}}}
 rcon.print(serpent.line(b.get_blueprint_entities())) local g = b.build_blueprint{surface = s, force = "player", position = {-15.5, -8.5}, build_mode = defines.build_mode.forced} rcon.print("ghosts " .. #g) st.destroy() end end
