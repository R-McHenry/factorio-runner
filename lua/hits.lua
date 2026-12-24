-- what a platform has lost: its ghosts, kind and place. No ARGS
for _, p in pairs(game.forces.player.platforms) do local s = p.surface if s then local t = {}
  for _, e in pairs(s.find_entities_filtered{type = {"entity-ghost", "tile-ghost"}}) do local k = e.ghost_name t[k] = (t[k] or "") .. " " .. math.floor(e.position.x) .. "," .. math.floor(e.position.y) end
  for k, v in pairs(t) do rcon.print(k .. ":" .. v) end
  for _, e in pairs(s.find_entities_filtered{name = "gun-turret"}) do local a = e.get_inventory(defines.inventory.turret_ammo) rcon.print("gun " .. e.position.x .. "," .. e.position.y .. " rounds " .. (a and a.get_item_count() or 0) .. " kills " .. e.kills .. " health " .. e.health) end end end
