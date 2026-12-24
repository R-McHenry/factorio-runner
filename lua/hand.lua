-- one hand, drill or machine: status, held, condition, signals. ARGS x,y ...
local s = game.surfaces.nauvis local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
for _, w in ipairs(ARGS.words) do local x, y = w:match("(-?%d+),(-?%d+)") if x then
  for _, e in pairs(s.find_entities_filtered{area = {{x + .1, y + .1}, {x + .9, y + .9}}}) do if e.type ~= "resource" then
    local t = {e.name, w, names[e.status] or "?"}
    if e.type == "inserter" then t[#t + 1] = "held " .. (e.held_stack.valid_for_read and e.held_stack.name or "-") end
    local c = e.get_control_behavior() if c then pcall(function() t[#t + 1] = "cond " .. serpent.line(c.circuit_condition) .. " disabled " .. tostring(c.disabled) end)
      for _, n in pairs{"red", "green"} do local sig = e.get_signals(defines.wire_connector_id["circuit_" .. n]) or {} local q = {} for _, v in pairs(sig) do q[#q + 1] = v.signal.name .. "=" .. v.count end t[#t + 1] = n .. ": " .. table.concat(q, " ") end end
    rcon.print(table.concat(t, " | ")) end end end end
