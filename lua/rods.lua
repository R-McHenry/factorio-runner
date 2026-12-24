-- BENCH: rods on a grid with accumulators and a load; then what came in. ARGS put|read
local s = game.planets.fulgora.surface local f = game.forces.player
if ARGS.words[1] == "put" then local n = 0
  for x = -10, 40, 12 do for y = 66, 106, 12 do local p = s.find_non_colliding_position("lightning-rod", {x, y}, 5, 1) if p and s.create_entity{name = "lightning-rod", position = p, force = f} then n = n + 1 end end end
  local a = 0 for x = -8, 40, 14 do for y = 68, 104, 14 do local p = s.find_non_colliding_position("substation", {x, y}, 6, 1) if p then s.create_entity{name = "substation", position = p, force = f} end
    for i = 1, 30 do local q = s.find_non_colliding_position("accumulator", {x + 3, y + 3}, 9, 1) if q then s.create_entity{name = "accumulator", position = q, force = f} a = a + 1 end end end end
  rcon.print(n .. " rods, " .. a .. " accumulators, solar " .. s.solar_power_multiplier .. " day " .. s.ticks_per_day)
else local e, a = 0, 0 for _, x in pairs(s.find_entities_filtered{name = "accumulator"}) do e = e + x.energy a = a + 1 end
  local p = s.find_entities_filtered{type = "electric-pole", limit = 1}[1] local o = {} for k, v in pairs(p.electric_network_statistics.output_counts) do o[#o + 1] = k .. " " .. math.floor(v / 1e6) .. " MJ" end
  rcon.print(game.tick .. " " .. a .. " accumulators hold " .. math.floor(e / 1e6) .. " MJ; made " .. table.concat(o, ", ") .. " daytime " .. s.daytime) end
