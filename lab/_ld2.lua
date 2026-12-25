local s=game.surfaces[1]
for _,e in pairs(s.find_entities_filtered{area={{-60,68},{-34,88}},type={"entity-ghost"}}) do rcon.print(e.ghost_name.." "..e.position.x..","..e.position.y) end
for _,e in pairs(s.find_entities_filtered{area={{-70,60},{-55,92}},name="stone-wall"}) do if math.abs(e.position.y-77)<1 then rcon.print("wall "..e.position.x..","..e.position.y) end end
for _,e in pairs(s.find_entities_filtered{area={{-66,40},{-30,92}},type={"ammo-turret","fluid-turret","electric-turret"}}) do rcon.print(e.name.." "..e.position.x..","..e.position.y) end
for _,e in pairs(s.find_entities_filtered{area={{-60,40},{-30,92}},type={"electric-pole"}}) do rcon.print(e.name.." "..e.position.x..","..e.position.y.." net "..e.electric_network_id) end
