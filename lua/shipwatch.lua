-- one line on the ship under way: where, power made against wanted, what stands
local s, h, p0 for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then s = p.surface h = p.hub p0 = p end end
local q = s.find_entities_filtered{type = "electric-pole", limit = 1}[1] local a, w = 0, 0
if q then local x = q.electric_network_statistics for n in pairs(x.output_counts) do a = a + x.get_flow_count{name = n, category = "output", precision_index = defines.flow_precision_index.one_minute} * 60 / 1e3 end end
local sat = 0 local n = 0 for _, e in pairs(s.find_entities_filtered{type = "inserter"}) do n = n + 1 sat = sat + e.energy / e.electric_buffer_size end
rcon.print(string.format("t %.2f dist %s loc %s made %.0f kW hands %.2f panels %d guns %d mags %d hub %d fuel %.0f", game.tick / 216000, tostring(p0.distance and math.floor(p0.distance * 100) / 100), tostring(p0.space_location and p0.space_location.name), a, n > 0 and sat / n or 0, s.count_entities_filtered{type = "solar-panel"}, s.count_entities_filtered{name = "gun-turret"}, h.get_item_count("firearm-magazine"), h.health, s.find_entities_filtered{type = "storage-tank"}[1].get_fluid_count()))
