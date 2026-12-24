-- a hand's filters now, and the belt cell it takes from. ARGS x x,y ...
for _, w in ipairs(ARGS.words) do local x, y = w:match("(-?%d+),(-?%d+)") if x then
  for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{type = "inserter", area = {{x + .1, y + .1}, {x + .9, y + .9}}}) do local t = {} for i = 1, e.filter_slot_count do local f = e.get_filter(i) t[#t + 1] = f and (type(f.name) == "string" and f.name or f.name.name) or "-" end
    local b = game.surfaces.nauvis.find_entities_filtered{type = "transport-belt", position = e.pickup_position}[1] local q = {} if b then for i = 1, 2 do for _, c in pairs(b.get_transport_line(i).get_contents()) do q[#q + 1] = i .. ":" .. c.name .. " " .. c.count end end end
    rcon.print(w .. " mode " .. tostring(e.inserter_filter_mode) .. " use " .. tostring(e.use_filters) .. " | " .. table.concat(t, " ") .. " | takes from " .. e.pickup_position.x .. "," .. e.pickup_position.y .. ": " .. table.concat(q, ", ")) end end end
