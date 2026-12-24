-- what the green net of the thing on x,y reads. ARGS x,y
local s = game.surfaces.nauvis
for _, w in ipairs(ARGS.words) do local x, y = w:match("(-?%d+),(-?%d+)")
  for _, e in pairs(s.find_entities_filtered{force = "player", area = {{x + .1, y + .1}, {x + .9, y + .9}}}) do
    local n = e.get_circuit_network(defines.wire_connector_id.circuit_green) local t = {}
    if n then for _, g in pairs(n.signals or {}) do t[#t + 1] = g.signal.name .. " " .. g.count end rcon.print(e.name .. " " .. w .. " connected " .. n.connected_circuit_count .. ": " .. table.concat(t, ", ")) end
    local cb = e.get_control_behavior() if cb and e.type == "transport-belt" then rcon.print("  mode " .. tostring(cb.read_contents) .. " " .. tostring(cb.read_contents_mode)) end
    if cb and e.type == "inserter" then rcon.print("  enable " .. tostring(cb.circuit_enable_disable) .. " " .. serpent.line(cb.circuit_condition) .. " disabled " .. tostring(cb.disabled)) end
  end end
