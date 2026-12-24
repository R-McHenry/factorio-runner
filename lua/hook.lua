-- hook X,Y:X,Y ...: a copper wire between the poles (standing or ordered) on each pair of cells, as a player strings it
local s, n, bad = game.surfaces.nauvis, 0, {}
local function pole(x, y)
  local box = {{x, y}, {x + 1, y + 1}}
  for _, e in pairs(s.find_entities_filtered{area = box, type = "electric-pole"}) do return e end
  for _, e in pairs(s.find_entities_filtered{area = box, type = "entity-ghost", ghost_type = "electric-pole"}) do return e end
end
for _, w in ipairs(ARGS.words) do
  local a, b, c, d = w:match("(-?%d+),(-?%d+):(-?%d+),(-?%d+)") a, b, c, d = tonumber(a), tonumber(b), tonumber(c), tonumber(d)
  local p, q = pole(a, b), pole(c, d)
  if p and q then
    local k = defines.wire_connector_id.pole_copper
    if p.get_wire_connector(k, true).connect_to(q.get_wire_connector(k, true), false) then n = n + 1 end
  else bad[#bad + 1] = w end
end
rcon.print(n .. " wires" .. (#bad > 0 and " MISSING " .. table.concat(bad, " ") or ""))
