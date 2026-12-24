-- what the logistic robots are at: orders, cargo, charge
local s=game.surfaces.nauvis local c,h,b={},{},{0,0,0,0} 
for _,r in pairs(s.find_entities_filtered{name="logistic-robot"}) do local q=r.robot_order_queue local o=q and q[1] local k="idle" if o then local t=o.target k=tostring(o.type) for n,v in pairs(defines.robot_order_type) do if v==o.type then k=n end end if t then k=k.." "..t.name.." "..math.floor(t.position.x)..","..math.floor(t.position.y) end if o.target_item then k=k.." "..tostring(o.target_item.name and (o.target_item.name.name or o.target_item.name)) end end c[k]=(c[k] or 0)+1
 local g=r.get_inventory(1) local x=g and g[1].valid_for_read and g[1].name or "empty" h[x]=(h[x] or 0)+1 local e=math.min(4,1+math.floor(4*r.energy/1500000)) b[e]=b[e]+1 end
local o={} for k,v in pairs(c) do o[#o+1]=v.." "..k end table.sort(o,function(a,b) return tonumber(a:match("%d+"))>tonumber(b:match("%d+")) end)
rcon.print(table.concat(o,"\n",1,math.min(14,#o)).."\ncargo "..serpent.line(h).." charge quarters "..serpent.line(b))
for _,p in pairs(s.find_entities_filtered{name="roboport"}) do local l=p.logistic_cell rcon.print("port "..p.position.x..","..p.position.y.." charging "..l.charging_robot_count.." waiting "..l.to_charge_robot_count.." stationed "..l.stationed_logistic_robot_count) end
