-- the circuit wires of what stands on a cell. ARGS x,y
local s = game.surfaces.nauvis
for _, w in ipairs(ARGS.words) do local x, y = w:match("(-?%d+),(-?%d+)")
  for _, e in pairs(s.find_entities_filtered{force = "player", area = {{x + .1, y + .1}, {x + .9, y + .9}}}) do
    for id, c in pairs(e.get_wire_connectors(false)) do if id == defines.wire_connector_id.circuit_red or id == defines.wire_connector_id.circuit_green then
      for _, k in pairs(c.connections) do rcon.print(e.name .. " " .. (id == defines.wire_connector_id.circuit_red and "red" or "green") .. " -> " .. k.target.owner.name .. " " .. k.target.owner.position.x .. "," .. k.target.owner.position.y .. (k.origin and " " .. k.origin or "")) end end end
  end end
