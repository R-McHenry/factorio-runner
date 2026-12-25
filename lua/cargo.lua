-- what the logistic robots carry, how many sit at chargers, and what is still to come per requester
local s,F=game.surfaces.nauvis,game.forces.player local c,n,idle={},0,0 for _,r in pairs(s.find_entities_filtered{name="logistic-robot",force=F}) do n=n+1 local i=r.get_inventory(defines.inventory.robot_cargo) local k="empty" if i and not i.is_empty() then local x=i.get_contents()[1] k=x.name.."*"..x.count end c[k]=(c[k] or 0)+1 end
local o={} for k,v in pairs(c) do o[#o+1]={v,k} end table.sort(o,function(a,b) return a[1]>b[1] end) for i,x in ipairs(o) do o[i]=x[2]..":"..x[1] end
local net for _,w in pairs(F.logistic_networks.nauvis or {}) do if not net or #w.cells>#net.cells then net=w end end
local ch={} for _,e in pairs(net.cells) do ch[#ch+1]=math.floor(e.owner.position.x)..","..math.floor(e.owner.position.y).." charging "..e.charging_robot_count.." waiting "..e.to_charge_robot_count.." in "..e.stationed_logistic_robot_count.."/"..e.stationed_construction_robot_count end
rcon.print("robots out "..n.." | "..table.concat(o,", ").."\n"..table.concat(ch,"; ").."\ncapacity bonus "..F.worker_robots_storage_bonus.." speed "..F.worker_robots_speed_modifier)
