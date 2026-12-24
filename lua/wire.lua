-- a copper wire by hand between two poles: on|off X1,Y1 X2,Y2
local s=game.surfaces.nauvis local function at(w) local x,y=w:match("([^,]+),([^,]+)") return s.find_entities_filtered{type="electric-pole",position={tonumber(x),tonumber(y)},radius=.8}[1] end
local w=ARGS.words local C=defines.wire_connector_id.pole_copper local a,b=at(w[2]).get_wire_connector(C,true),at(w[3]).get_wire_connector(C,true)
if w[1]=="on" then rcon.print(tostring(a.connect_to(b))) else rcon.print(tostring(a.disconnect_from(b))) end
