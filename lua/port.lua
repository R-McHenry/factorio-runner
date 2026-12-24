-- roboports of a surface: ARGS SURFACE
local s = game.surfaces[ARGS.words[1]]
for _, r in pairs(s.find_entities_filtered{name = "roboport"}) do
  local n = r.logistic_network
  rcon.print(serpent.line(r.position) .. " energy " .. math.floor(r.energy / 1e3) .. "kJ status " .. tostring(r.status) .. " robots " .. r.get_inventory(1).get_item_count() .. (n and (" net con " .. n.available_construction_robots .. "/" .. n.all_construction_robots .. " log " .. n.all_logistic_robots .. " items " .. serpent.line(n.get_contents()):sub(1, 500)) or " no net") .. " force " .. r.force.name)
end
for _, p in pairs(s.find_entities_filtered{name = "cargo-landing-pad"}) do rcon.print("pad " .. serpent.line(p.position) .. " net " .. tostring(p.logistic_network ~= nil) .. " " .. serpent.line(p.get_inventory(1) and p.get_inventory(1).get_contents() or {}):sub(1, 300)) end
local e = 0 for _, p in pairs(s.find_entities_filtered{name = "solar-panel"}) do e = e + 1 end rcon.print("panels " .. e .. " dark " .. s.darkness .. " robots " .. s.count_entities_filtered{type = "construction-robot"})
