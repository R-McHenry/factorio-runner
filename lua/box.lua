-- what the chests near a cell hold. ARGS x,y[,r]
for _, w in ipairs(ARGS.words) do local x, y, r = w:match("(-?%d+),(-?%d+),?(%d*)") if x then r = tonumber(r) or 3
  for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{type = {"container", "logistic-container"}, area = {{x - r, y - r}, {x + r, y + r}}}) do local t = {} for _, c in pairs(e.get_inventory(1).get_contents()) do t[#t + 1] = c.name .. " " .. c.count end rcon.print(e.name .. " " .. e.position.x .. "," .. e.position.y .. ": " .. table.concat(t, ", ")) end end end
