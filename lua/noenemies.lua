-- this run has no enemies: a planet's surface is made with the map's own no-enemies switch before any of it is generated.  planet=NAME [radius=CHUNKS]
local p = game.planets[ARGS.kv.planet] local had = p.surface ~= nil local s = p.surface or p.create_surface()
local m = s.map_gen_settings m.no_enemies_mode = true m.territory_settings = nil m.peaceful_mode = false
if m.autoplace_controls and m.autoplace_controls["gleba_enemy_base"] then m.autoplace_controls["gleba_enemy_base"] = {frequency = 0, size = 0, richness = 0} end
s.map_gen_settings = m s.no_enemies_mode = true
if ARGS.kv.radius then s.request_to_generate_chunks({0, 0}, tonumber(ARGS.kv.radius)) s.force_generate_chunk_requests() end
rcon.print(s.name .. " had=" .. tostring(had) .. " seed " .. m.seed .. " territories " .. #s.get_territories() .. " enemies " .. s.count_entities_filtered{force = "enemy"} .. " worms " .. s.count_entities_filtered{type = "segmented-unit"})
