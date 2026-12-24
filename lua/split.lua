-- The wire cutter: copper wires between poles west of x 9 (the port's and the plant's) and the rest are cut, so the empty roboport does not drink the benches' sun. poles.lua joins them again.
local s,F=game.surfaces.nauvis,game.forces.player local id=defines.wire_connector_id.pole_copper local n=0
local P=s.find_entities_filtered{type="electric-pole",force=F} for _,e in pairs(s.find_entities_filtered{ghost_type="electric-pole",force=F}) do P[#P+1]=e end
for _,e in pairs(P) do if e.position.x<9 then local c=e.get_wire_connector(id,true) for _,w in pairs(c.connections) do if w.target.owner.position.x>=9 then c.disconnect_from(w.target) n=n+1 end end end end
rcon.print("cut "..n)
