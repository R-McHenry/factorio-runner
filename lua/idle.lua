-- every machine that does not work, by what it makes and why, with what it holds. ARGS: x0,y0,x1,y1 (optional)
local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
local a if ARGS.words[1] then local x0, y0, x1, y1 = ARGS.words[1]:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)') a = {{tonumber(x0), tonumber(y0)}, {tonumber(x1), tonumber(y1)}} end
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{force = 'player', type = {'assembling-machine', 'rocket-silo'}, area = a}) do
  local r = e.get_recipe() local s = names[e.status]
  if s ~= 'working' then local c = {} local i = e.get_inventory(defines.inventory.crafter_input or defines.inventory.assembling_machine_input) for _, it in pairs(i and i.get_contents() or {}) do c[#c + 1] = it.name .. ' ' .. it.count end
    local ok, fl = pcall(function() return e.get_fluid_contents() end) if ok and fl then for n, q in pairs(fl) do c[#c + 1] = n .. " " .. math.floor(q) end end
    rcon.print(e.name:sub(1, 12) .. ' ' .. math.floor(e.position.x) .. ',' .. math.floor(e.position.y) .. ' ' .. (r and r.name or '-') .. ' ' .. s .. ' | ' .. table.concat(c, ', ')) end
end
