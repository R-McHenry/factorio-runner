-- storage picture
local s=game.surfaces.gleba local n=s.find_logistic_network_by_position({70,100},"player") local free,tot=0,0 local r=""
for _,e in pairs(s.find_entities_filtered{name="storage-chest"}) do local i=e.get_inventory(1) local f=i.count_empty_stacks() free=free+f tot=tot+#i if e.position.x<100 then r=r..math.floor(e.position.x)..","..math.floor(e.position.y).."="..f..(e.storage_filter and ("("..e.storage_filter.name.name:sub(1,8)..")") or "").." " end end
rcon.print("slots free "..free.." of "..tot.." | "..r) r="" local t=n.get_contents() table.sort(t,function(a,b) return a.count>b.count end) for i=1,45 do if t[i] then r=r..t[i].name.."="..t[i].count.." " end end rcon.print(r)
rcon.print("robots free "..n.available_logistic_robots.."/"..n.all_logistic_robots.." c "..n.available_construction_robots.."/"..n.all_construction_robots)
