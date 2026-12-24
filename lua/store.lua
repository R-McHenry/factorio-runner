-- reading: the store's wire at the kit's roboport, and the ring's inner machine at -14,29
local s=game.surfaces.nauvis
for _,q in pairs{{"roboport",8,8},{"assembling-machine-1",-13.5,29.5},{"inserter",-13.5,31.5}} do local p=s.find_entities_filtered{name=q[1],position={q[2],q[3]},radius=1}[1]
 if p then local n=p.get_circuit_network(defines.wire_connector_id.circuit_green) local o={} for _,x in pairs(n and n.signals or {}) do if x.signal.name=="transport-belt" or x.signal.name=="inserter" then o[#o+1]=x.signal.name.."="..x.count end end
 local cb=p.get_control_behavior() rcon.print(q[1].." conn "..(n and n.connected_circuit_count or "-").." id "..(n and n.network_id or "-").." "..table.concat(o," ").." "..(q[1]~="roboport" and serpent.line(cb.circuit_condition) or "")) end end
for _,c in pairs(s.find_entities_filtered{type={"logistic-container"}}) do local k=c.get_item_count("transport-belt") if k>0 then rcon.print(c.name.." "..c.position.x..","..c.position.y.." belts "..k.." net "..(c.logistic_network and c.logistic_network.network_id or "-")) end end
