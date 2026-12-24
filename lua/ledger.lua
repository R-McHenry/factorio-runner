-- reading: what the ring's red wire says, how evolved the enemy is, and who is near the base
local s=game.surfaces.nauvis
for _,b in pairs(s.find_entities_filtered{name={"transport-belt","fast-transport-belt"},force="player",area={{-20,20},{0,60}}}) do local cb=b.get_control_behavior() if cb and cb.read_contents then local n=b.get_circuit_network(defines.wire_connector_id.circuit_red) local o={} for _,x in pairs(n and n.signals or {}) do o[#o+1]=x.signal.name.."="..x.count end rcon.print("ring "..b.position.x..","..b.position.y.." "..table.concat(o," ")) end end
local f=game.forces.player local lab,work=0,0 for _,l in pairs(s.find_entities_filtered{name="lab"}) do lab=lab+1 if l.status==defines.entity_status.working then work=work+1 end end
rcon.print("labs "..work.."/"..lab.." research "..(f.current_research and f.current_research.name.." "..math.floor(f.research_progress*100).."%" or "-").." queue "..#f.research_queue)
rcon.print(string.format("evolution %.3f pollution %.0f",game.forces.enemy.get_evolution_factor(s),s.get_total_pollution()))
