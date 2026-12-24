-- robotsfirst.lua: when construction robots are few: far ghosts and every other fetching order are cancelled, and the spare robots are asked into the ports next to their chest
local s=game.surfaces.nauvis local f=game.forces.player local g,p=0,0
for _,e in pairs(s.find_entities_filtered{type="entity-ghost"}) do if e.position.x<-300 or e.ghost_name:find("turret") then e.destroy() g=g+1 end end
for _,e in pairs(s.find_entities_filtered{type="item-request-proxy",force=f}) do e.destroy() p=p+1 end
local have=0 for _,n in pairs(f.logistic_networks.nauvis or {}) do have=have+n.get_item_count("construction-robot") end
local P=s.find_entities_filtered{name="roboport",force=f} table.sort(P,function(a,b) return (a.position.x-132)^2+(a.position.y+4)^2<(b.position.x-132)^2+(b.position.y+4)^2 end)
local asked=0 for i=1,3 do local v=P[i].get_inventory(defines.inventory.roboport_robot) local spots={} for k=1,#v do local st=v[k] local room=(not st.valid_for_read) and 50 or (st.name=="construction-robot" and 50-st.count or 0) local c=math.min(room,have,20) if c>0 then spots[#spots+1]={inventory=defines.inventory.roboport_robot,stack=k-1,count=c} have=have-c asked=asked+c break end end
 if #spots>0 then s.create_entity{name="item-request-proxy",position=P[i].position,force=f,target=P[i],modules={{id={name="construction-robot",quality="normal"},items={in_inventory=spots}}}} end end
rcon.print("ghosts off "..g..", orders off "..p..", robots asked "..asked)
