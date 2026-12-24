-- ghosts on the ship: the returned carbonic chunks and some carbon go by belt into the hold (built from what the hold has)
local s for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then s = p.surface end end
local D = defines.direction local n = 0
for _, e in pairs(s.find_entities_filtered{type = "item-entity", area = {{7, 6}, {8, 7}}}) do e.order_deconstruction("player") end
local function g(name, x, y, d, f) local e = s.create_entity{name = "entity-ghost", inner_name = name, position = {x + .5, y + .5}, direction = d, force = "player", raise_built = true}
  if e then n = n + 1 if f then e.use_filters = true e.set_filter(1, {name = f, quality = "normal"}) end end end
g("transport-belt", 6, 6, D.east) g("transport-belt", 7, 6, D.north) g("transport-belt", 7, 5, D.north) g("transport-belt", 7, 4, D.north)
g("transport-belt", 7, 3, D.west) g("transport-belt", 6, 3, D.west) g("transport-belt", 5, 3, D.west)
g("inserter", 4, 3, D.east) g("inserter", 6, 7, D.south, "carbon")
rcon.print("ghosts " .. n)
