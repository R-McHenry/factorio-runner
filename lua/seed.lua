local s = game.surfaces.fulgora
local function st(e) for k, v in pairs(defines.entity_status) do if v == e.status then return k end end return "?" end
for _, e in pairs(s.find_entities_filtered{area = {{24, 85}, {45, 93}}, type = {"inserter", "constant-combinator", "arithmetic-combinator", "decider-combinator"}}) do local t = {}
  for _, k in pairs{"circuit_red", "circuit_green", "combinator_output_red", "combinator_output_green"} do local ok, q = pcall(function() return e.get_signals(defines.wire_connector_id[k]) end) if ok and q then for _, v in pairs(q) do t[#t + 1] = k:sub(-3) .. ":" .. v.signal.name .. "=" .. v.count end end end
  rcon.print(e.name .. " " .. e.position.x .. "," .. e.position.y .. " " .. st(e) .. " " .. (e.type == "inserter" and e.held_stack.valid_for_read and e.held_stack.name or "") .. " | " .. table.concat(t, " ")) end
for _, g in pairs(s.find_entities_filtered{type = "entity-ghost", ghost_name = {"offshore-pump", "pipe", "pipe-to-ground"}}) do rcon.print("ghost " .. g.ghost_name .. " " .. serpent.line(g.position)) end
for _, p in pairs(s.find_entities_filtered{name = "cargo-landing-pad"}) do local t = {} for _, c in pairs(p.get_inventory(1).get_contents()) do t[#t + 1] = c.name .. " " .. c.count end rcon.print(table.concat(t, ", ")) end
