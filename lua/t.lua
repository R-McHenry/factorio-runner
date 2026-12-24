local p = game.forces.player.platforms[1] or select(2, next(game.forces.player.platforms))
for _, q in pairs(game.forces.player.platforms) do p = q end
local s = p.surface
rcon.print(serpent.line{p.name, p.state, p.paused, s.name, hubs = p.hub.position, health = p.hub.health})
local g = s.find_entities_filtered{type = "tile-ghost"} local a = {} for i = 1, 5 do if g[i] then a[i] = {g[i].position.x, g[i].position.y, g[i].force.name} end end rcon.print(#g .. serpent.line(a))
local x0, x1, y0, y1 = 99, -99, 99, -99 for _, t in pairs(s.find_tiles_filtered{name = "space-platform-foundation"}) do x0 = math.min(x0, t.position.x) x1 = math.max(x1, t.position.x) y0 = math.min(y0, t.position.y) y1 = math.max(y1, t.position.y) end
rcon.print(serpent.line{x0, x1, y0, y1})
