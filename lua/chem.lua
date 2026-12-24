-- chemical plants and refineries: recipe, place, status, what they hold. ARGS x
local s = game.surfaces.nauvis local n = {} for k, v in pairs(defines.entity_status) do n[v] = k end
for _, e in pairs(s.find_entities_filtered{name = {"chemical-plant", "oil-refinery"}, force = "player"}) do local r = e.get_recipe() local o = {} for i = 1, e.fluids_count do local f = e.get_fluid(i) o[#o + 1] = f and f.name .. math.floor(f.amount) or "-" end for _, q in pairs(e.get_inventory(2).get_contents()) do o[#o + 1] = q.name .. q.count end
 rcon.print((r and r.name or "-") .. " " .. e.position.x .. "," .. e.position.y .. " " .. n[e.status] .. " " .. table.concat(o, " ")) end
