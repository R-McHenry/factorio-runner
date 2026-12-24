-- pumpjacks: place, status, fluid, what stands at their mouths. ARGS x
local s = game.surfaces.nauvis local n = {} for k, v in pairs(defines.entity_status) do n[v] = k end
for _, e in pairs(s.find_entities_filtered{name = "pumpjack", force = "player"}) do local f = e.get_fluid(1) local r = s.find_entities_filtered{type = "resource", position = e.position}[1] local c = {}
 rcon.print(e.position.x .. "," .. e.position.y .. " dir " .. e.direction .. " " .. n[e.status] .. " " .. (f and f.name .. " " .. math.floor(f.amount) or "-") .. " yield " .. tostring(r and math.floor(r.amount / 3000)) .. "% " .. table.concat(c, " ")) end
