-- step=1: two pipes of the fuel line make room; step=2: the pump's ghost; step=3 max=V: wired to the hub, it runs while the ship is slower than V km/s
local s, h for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then s = p.surface h = p.hub end end
if ARGS.kv.step == "1" then for _, y in pairs{18.5, 19.5} do for _, e in pairs(s.find_entities_filtered{name = "pipe", position = {10.5, y}}) do e.order_deconstruction("player") end end rcon.print("line opened")
elseif ARGS.kv.step == "2" then local e = s.create_entity{name = "entity-ghost", inner_name = "pump", position = {10.5, 19}, direction = defines.direction.south, force = "player"} rcon.print("ghost " .. tostring(e ~= nil))
else local e = s.find_entities_filtered{name = "pump"}[1] if not e then rcon.print("no pump") return end
  local R = defines.wire_connector_id.circuit_red e.get_wire_connector(R, true).connect_to(h.get_wire_connector(R, true), false)
  local hc = h.get_or_create_control_behavior() hc.read_speed = true hc.speed_signal = {type = "virtual", name = "signal-V"}
  local c = e.get_or_create_control_behavior() c.circuit_enable_disable = true
  c.circuit_condition = {first_signal = {type = "virtual", name = "signal-V"}, comparator = "<", constant = tonumber(ARGS.kv.max or 60)}
  rcon.print("pump runs under " .. (ARGS.kv.max or 60) .. " at " .. serpent.line(e.position)) end
