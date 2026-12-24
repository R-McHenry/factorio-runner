-- iron from the drills to the plates: drills by field and status, furnaces by recipe and status. ARGS x
local s = game.surfaces.nauvis local n = {} for k, v in pairs(defines.entity_status) do n[v] = k end local c = {}
local function add(k) c[k] = (c[k] or 0) + 1 end
for _, e in pairs(s.find_entities_filtered{type = "mining-drill", force = "player"}) do local t = e.mining_target add("drill " .. (t and t.name or "-") .. " " .. math.floor(e.position.x / 100) * 100 .. "," .. math.floor(e.position.y / 100) * 100 .. " " .. n[e.status]) end
for _, e in pairs(s.find_entities_filtered{type = "furnace", force = "player"}) do local r = e.get_recipe() or e.previous_recipe r = r and (type(r) == "string" and r or type(r.name) == "string" and r.name or r.name and r.name.name) or "-" add("furnace " .. e.name .. " " .. tostring(r) .. " " .. (e.position.x > -30 and e.position.y > 30 and "core" or e.position.x < -120 and "rust" or "blue") .. " " .. n[e.status]) end
local k = {} for a in pairs(c) do k[#k + 1] = a end table.sort(k) for _, a in ipairs(k) do rcon.print(a .. " " .. c[a]) end
