-- the carbon hand moved to 8,7 (a pole stands at 6,6), and capped: call once for the ghosts, again with cap=N when they are built
local s, h for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then s = p.surface h = p.hub end end
if not ARGS.kv.cap then
  for _, e in pairs(s.find_entities_filtered{type = "entity-ghost"}) do e.destroy() end
  for _, e in pairs(s.find_entities_filtered{type = "inserter", position = {6.5, 7.5}, radius = .4}) do e.order_deconstruction("player") end
  s.create_entity{name = "entity-ghost", inner_name = "transport-belt", position = {8.5, 6.5}, direction = defines.direction.west, force = "player"}
  local e = s.create_entity{name = "entity-ghost", inner_name = "inserter", position = {8.5, 7.5}, direction = defines.direction.south, force = "player"} e.use_filters = true e.set_filter(1, {name = "carbon", quality = "normal"})
  rcon.print("ghosts set")
else
  local i = s.find_entities_filtered{type = "inserter", position = {8.5, 7.5}, radius = .4}[1] if not i then rcon.print("not built") return end
  local R = defines.wire_connector_id.circuit_red i.get_wire_connector(R, true).connect_to(h.get_wire_connector(R, true), false)
  local c = i.get_or_create_control_behavior() c.circuit_enable_disable = true
  c.circuit_condition = {first_signal = {type = "item", name = "carbon"}, comparator = "<", constant = tonumber(ARGS.kv.cap)}
  rcon.print("capped") end
