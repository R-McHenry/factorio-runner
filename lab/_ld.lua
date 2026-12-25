local s=game.surfaces[1]
for _,t in pairs(s.find_entities_filtered{type="train-stop",force="player"}) do if t.backer_name:find("^Load") then
 local n={} for _,c in pairs(s.find_entities_filtered{position=t.position,radius=26,type={"container","logistic-container"}}) do for _,i in pairs(c.get_inventory(1).get_contents()) do n[i.name]=(n[i.name] or 0)+i.count end end
 local st={} for _,c in pairs(s.find_entities_filtered{position=t.position,radius=26,type="inserter"}) do for k,v in pairs(defines.entity_status) do if v==c.status then st[k]=(st[k] or 0)+1 end end end
 rcon.print(t.position.x..","..t.position.y.." "..serpent.line(n).." "..serpent.line(st)) end end
for _,p in pairs(s.find_entities_filtered{type="resource",area={{-100,-150},{255,120}}}) do end
