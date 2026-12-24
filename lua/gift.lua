-- TEST BENCH ONLY: a platform's hub filled up free to a list, and the kit's spidertron in it. ARGS name=P ITEM:N ...
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name then local h = p.hub.get_inventory(defines.inventory.hub_main)
  for _, w in ipairs(ARGS.words) do local n, c = w:match("^(%S+):(%d+)$") if n then local k = tonumber(c) - h.get_item_count(n) if k > 0 and h.insert{name = n, count = k} < k then rcon.print("no room " .. n) end end end
  local v = game.surfaces.nauvis.find_entities_filtered{type = "spider-vehicle"}[1] if v then v.health = 3000 v.get_inventory(defines.inventory.spider_trunk).clear() rcon.print("folded " .. tostring(v.mine{inventory = h, force = true, raise_destroyed = true})) end
  rcon.print("free slots " .. h.count_empty_stacks()) end end
