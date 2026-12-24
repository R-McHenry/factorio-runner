-- the gate belts: signals and whether they run. ARGS x X,Y ...
local s = game.surfaces.nauvis
for _, w in ipairs(ARGS.words) do local x, y = w:match("(-?%d+),(-?%d+)") if x then for _, e in pairs(s.find_entities_filtered{type = "transport-belt", area = {{x + .1, y + .1}, {x + .9, y + .9}}}) do
  local c = e.get_control_behavior() local t = {} for _, k in pairs{"circuit_red", "circuit_green"} do for _, q in pairs(e.get_signals(defines.wire_connector_id[k]) or {}) do t[#t + 1] = k:sub(9, 9) .. ":" .. q.signal.name .. "=" .. q.count end end
  rcon.print(w .. " " .. e.name .. " on " .. tostring(c and c.circuit_enable_disable) .. " disabled " .. tostring(c and c.disabled) .. " holds " .. #e.get_transport_line(1) .. "+" .. #e.get_transport_line(2) .. " | " .. table.concat(t, " ")) end end end
