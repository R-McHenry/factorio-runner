-- The reactor kept alive: a hand and a chest for the spent cells (at 50 it stops for good), and the feeding hand wired to its heat: a cell only below 560 degrees.   spent.lua a=1
local s=game.surfaces.nauvis local F="player" local g=defines.wire_connector_id.circuit_green
if #s.find_entities_filtered{area={{-15,-13},{-14,-12}}}==0 then s.create_entity{name="entity-ghost",inner_name="inserter",position={-14.5,-12.5},direction=defines.direction.east,force=F} s.create_entity{name="entity-ghost",inner_name="passive-provider-chest",position={-15.5,-12.5},force=F} end
local r=s.find_entities_filtered{name="nuclear-reactor"}[1] local h=s.find_entities_filtered{name="inserter",position={-14.5,-13.5}}[1]
local b=r.get_or_create_control_behavior() b.read_temperature=true b.temperature_signal={type="virtual",name="signal-T"} pcall(function() b.read_fuel=false end)
h.get_wire_connector(g,true).connect_to(r.get_wire_connector(g,true),false) local c=h.get_or_create_control_behavior() c.circuit_enable_disable=true c.circuit_condition={first_signal={type="virtual",name="signal-T"},comparator="<",constant=tonumber(ARGS.kv.t or 560)}
rcon.print("N spent hand laid, cells below 560 degrees")
