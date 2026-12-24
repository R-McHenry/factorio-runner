-- order out the volcanic rocks and chimneys (and trees, with trees=yes) of a box: what a player's deconstruction planner does. ARGS X0 Y0 X1 Y1; never on a demolisher's ground
local s, f, w = game.surfaces.vulcanus, game.forces.player, ARGS.words
local a = {{tonumber(w[1]), tonumber(w[2])}, {tonumber(w[3]), tonumber(w[4])}}
local n, t = 0, {'simple-entity'} if ARGS.kv.trees == 'yes' then t[2] = 'tree' end
for _, e in pairs(s.find_entities_filtered{area = a, type = t}) do
  if not s.get_territory_for_chunk{math.floor(e.position.x / 32), math.floor(e.position.y / 32)} and not e.to_be_deconstructed() and e.prototype.mineable_properties.minable and e.order_deconstruction(f) then n = n + 1 end end
rcon.print('rocks ordered: ' .. n)
