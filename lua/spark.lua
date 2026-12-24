local s = game.surfaces.fulgora
local function st(e) for k, v in pairs(defines.entity_status) do if v == e.status then return k end end return "?" end
for _, e in pairs(s.find_entities_filtered{area = {{31, 78}, {43, 87}}, type = {"inserter", "assembling-machine", "transport-belt", "electric-pole", "logistic-container"}}) do
  if e.type == "transport-belt" then local t = {} for i = 1, 2 do for _, q in pairs(e.get_transport_line(i).get_contents()) do t[#t + 1] = q.name .. q.count end end rcon.print("belt " .. e.position.x .. "," .. e.position.y .. " " .. table.concat(t, " "))
  elseif e.type ~= "electric-pole" then rcon.print(e.name .. " " .. e.position.x .. "," .. e.position.y .. " " .. st(e) .. " " .. (e.type == "assembling-machine" and serpent.line(e.get_inventory(2).get_contents()) or e.type == "inserter" and (e.held_stack.valid_for_read and e.held_stack.name or "") .. " energy " .. e.energy or "")) end end
local n = 0 for _, e in pairs(s.find_entities_filtered{name = "solar-panel"}) do n = n + 1 end rcon.print("panels " .. n .. " dark " .. s.darkness .. " daytime " .. s.daytime)
