-- the link worked by hand until the switch stands: closed over 70% charge, open under 30% (station accumulators at x>=130)
local s=game.surfaces.nauvis local C=defines.wire_connector_id.pole_copper
local e,m=0,0 for _,a in pairs(s.find_entities_filtered{type="accumulator",area={{128,-30},{145,0}}}) do e=e+a.energy m=m+5e6 end
local function at(x,y) return s.find_entities_filtered{type="electric-pole",position={x,y},radius=.8}[1].get_wire_connector(C,true) end
local a,b=at(98.5,-32.5),at(97,-36) local q=e/m if q>.7 then a.connect_to(b) elseif q<.3 then a.disconnect_from(b) end
rcon.print(string.format("%.2f %s",q,tostring(a.is_connected_to(b))))
