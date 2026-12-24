-- goods out of a ship's hold in a pod to Nauvis' landing pad, as the pad's own wish would send them. ARGS name=SHIP ITEM:N ...
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name then local pad = game.surfaces.nauvis.find_entities_filtered{name = "cargo-landing-pad"}[1]
 local h = p.hub.get_inventory(defines.inventory.hub_main) local pod = p.hub.create_cargo_pod() local v = pod.get_inventory(defines.inventory.cargo_unit)
 for _, w in ipairs(ARGS.words) do local k, c = w:match("^(%S+):(%d+)$") if k then local n = v.insert{name = k, count = math.min(tonumber(c), h.get_item_count(k))} if n > 0 then h.remove{name = k, count = n} end rcon.print("down " .. k .. " " .. n) end end
 pod.cargo_pod_destination = {type = defines.cargo_destination.station, station = pad} end end
