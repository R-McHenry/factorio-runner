-- what still stands on the ship, power, the guns' hands
local s, h for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then s = p.surface h = p.hub end end
local st = {} for k, v in pairs(defines.entity_status) do st[v] = k end local c = {}
for _, e in pairs(s.find_entities_filtered{force = "player"}) do c[e.name] = (c[e.name] or 0) + 1
  if e.type == "inserter" or e.type == "ammo-turret" then rcon.print(e.name .. " " .. e.position.x .. "," .. e.position.y .. " " .. (st[e.status] or "?") .. " hp " .. math.floor(e.health) .. " held " .. (e.type == "inserter" and e.held_stack.valid_for_read and e.held_stack.name or "-")) end end
rcon.print(serpent.line(c)) rcon.print("hub hp " .. math.floor(h.health) .. " ghosts " .. s.count_entities_filtered{type = "entity-ghost"} .. " tiles " .. #s.find_tiles_filtered{name = "space-platform-foundation"})
