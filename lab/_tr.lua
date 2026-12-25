local s=game.surfaces[1] local l=s.find_entities_filtered{type="locomotive",area={{-160,60},{-30,95}}}
rcon.print("trains "..tostring(l[1].train==l[2].train))
local t=l[1].train rcon.print(#t.carriages.." manual "..tostring(t.manual_mode).." sched "..(t.schedule and #t.schedule.records or "none").." group "..t.group.." state "..t.state.." speed "..t.speed.." x "..t.front_stock.position.x)
if t.manual_mode then t.manual_mode=false end
for k,v in pairs(defines.train_state) do if v==t.state then rcon.print(k) end end
