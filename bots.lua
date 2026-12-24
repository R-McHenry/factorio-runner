-- reading: robots by kind: how many in the air, their mean energy, what they carry, where
local s=game.surfaces.nauvis local o={}
for _,n in pairs{"construction-robot","logistic-robot"} do local k,e,c=0,0,{} local px,py=0,0 for _,r in pairs(s.find_entities_filtered{name=n}) do k=k+1 e=e+r.energy px=px+r.position.x py=py+r.position.y local i=r.get_inventory(defines.inventory.robot_cargo) for _,q in pairs(i.get_contents()) do c[q.name]=(c[q.name] or 0)+q.count end end
o[#o+1]=n.." "..k.." energy "..math.floor(e/math.max(k,1)/1000).."kJ at "..math.floor(px/math.max(k,1))..","..math.floor(py/math.max(k,1)).." "..serpent.line(c) end
for _,r in pairs(s.find_entities_filtered{name="roboport"}) do o[#o+1]="port "..r.position.x..","..r.position.y.." "..math.floor(r.energy/1e6).."MJ charging "..r.logistic_cell.charging_robot_count.." wait "..r.logistic_cell.to_charge_robot_count.." c "..r.logistic_cell.stationed_construction_robot_count.." l "..r.logistic_cell.stationed_logistic_robot_count end
rcon.print(table.concat(o,"\n"))
