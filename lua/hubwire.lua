-- The hub's wire to the pole beside it (as a player draws it): every machine then reads the hub's stock on green. ARGS surface=platform-N
local s=game.surfaces[ARGS.kv.surface]
local at={8.5,0.5}
local pole=s.find_entity("medium-electric-pole",at) or s.find_entities_filtered{ghost_name="medium-electric-pole",position=at}[1]
if not pole then rcon.print("no pole beside the hub") return end
local id=defines.wire_connector_id.circuit_green
local h=s.platform.hub.get_wire_connector(id,true) h.connect_to(pole.get_wire_connector(id,true),false)
local r="wires "..#h.connections
rcon.print(r)
