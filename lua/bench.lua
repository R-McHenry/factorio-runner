-- the workbenches' keeper: a hand left holding what the bench's present recipe does not take is ordered up by robots, and its ghost is put back when it is gone. No item is made here; it is a deconstruction order and a ghost.
local s = game.surfaces.nauvis
storage.bench = storage.bench or {} local B = storage.bench
local n = 0
for _, c in pairs{{17, 46}, {17, 53}} do
  local m = s.find_entities_filtered{name = 'assembling-machine-2', area = {{c[1] - 1, c[2] - 1}, {c[1] + 2, c[2] + 2}}, force = 'player'}[1]
  local r = m and m.get_recipe()
  if r then local need = {} for _, i in pairs(r.ingredients) do need[i.name] = true end
    for _, h in pairs(s.find_entities_filtered{type = 'inserter', area = {{c[1] - 3, c[2] - 2}, {c[1] + 4, c[2] + 3}}, force = 'player'}) do
      if h.drop_target == m and h.held_stack.valid_for_read and not need[h.held_stack.name] and not h.to_be_deconstructed() then
        B[#B + 1] = {h.name, h.position.x, h.position.y, h.direction, h.quality.name} h.order_deconstruction('player') n = n + 1 end end end
end
for i = #B, 1, -1 do local b = B[i]
  if not s.find_entities_filtered{name = b[1], position = {b[2], b[3]}, radius = 0.4}[1] then
    if s.create_entity{name = 'entity-ghost', inner_name = b[1], position = {b[2], b[3]}, direction = b[4], force = 'player', quality = b[5]} then table.remove(B, i) end end end
if n > 0 then rcon.print(n .. ' hands ordered up') end
