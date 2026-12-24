-- the silo: its network, its requests, its cargo. No ARGS
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{name = "rocket-silo"}) do
  local n = e.surface.find_logistic_network_by_position(e.position, "player")
  rcon.print("at " .. serpent.line(e.position) .. " network " .. tostring(n and n.network_id) .. " owned " .. tostring(e.logistic_network and e.logistic_network.network_id) .. " auto " .. tostring(e.use_transitional_requests))
  for i, p in pairs(e.get_logistic_point() or {}) do local f = {} for _, q in pairs(p.filters or {}) do f[#f + 1] = tostring(q.name or (q.value and q.value.name)) .. " " .. tostring(q.count or q.min) end rcon.print("point " .. tostring(i) .. " mode " .. p.mode .. " asks " .. table.concat(f, ", ") .. " coming " .. serpent.line(p.targeted_items_deliver)) end
  local c = e.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) rcon.print("cargo " .. serpent.line(c and c.get_contents())) end
for _, r in pairs(game.surfaces.nauvis.find_entities_filtered{name = "roboport"}) do local ok, m = pcall(function() return r.logistic_network.network_id .. " packs " .. r.logistic_network.get_item_count("space-platform-starter-pack") .. " logi robots " .. r.logistic_network.available_logistic_robots end) rcon.print("port " .. r.position.x .. "," .. r.position.y .. " net " .. tostring(m)) end
