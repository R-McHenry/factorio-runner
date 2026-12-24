-- the red wire from a platform's hub to the pole beside it (or its ghost), so that the hands read what the hold has. ARGS: surface=platform-N x=-2 y=-5
local s = game.surfaces[ARGS.kv.surface] local at = {(tonumber(ARGS.kv.x) or -2) + 0.5, (tonumber(ARGS.kv.y) or -5) + 0.5}
local p = s.find_entity('medium-electric-pole', at) or s.find_entities_filtered{ghost_name = 'medium-electric-pole', position = at}[1]
if not p then rcon.print('no pole at the hub') return end
local id = defines.wire_connector_id.circuit_red
rcon.print(tostring(s.platform.hub.get_wire_connector(id, true).connect_to(p.get_wire_connector(id, true), false)))
