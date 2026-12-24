-- grid: the station and the base at a glance
local s=game.surfaces.nauvis local n,f=0,0 for _,b in pairs(s.find_entities_filtered{name="boiler"}) do n=n+1 if b.energy>0 and b.status~=defines.entity_status.no_fuel then f=f+1 end end
local sw=s.find_entities_filtered{type="power-switch"}[1] local a,h={},{} for _,e in pairs(s.find_entities_filtered{type="accumulator",force="player"}) do local t=(e.position.x>130 and e.position.y<0) and a or h t[#t+1]=math.floor(e.energy/5e4) end
local function sum(t) local x=0 for _,v in pairs(t) do x=x+v end return x end
local cd,cs=0,"" for _,b in pairs(s.find_entities_filtered{type="mining-drill",area={{30,40},{62,62}}}) do if b.mining_target and b.mining_target.name=="coal" then cd=cd+1 local k for n,v in pairs(defines.entity_status) do if v==b.status then k=n end end cs=cs..k:sub(1,5).." " end end
local coal=0 for _,b in pairs(s.find_entities_filtered{type={"transport-belt","underground-belt"},area={{52,-16},{142,60}}}) do for i=1,2 do coal=coal+b.get_transport_line(i).get_item_count("coal") end end
local lp=0 for _,m in pairs(s.find_entities_filtered{type="roboport",force="player"}) do if m.status==defines.entity_status.low_power then lp=lp+1 end end
rcon.print("t"..game.tick.." boilers lit "..f.."/"..n.." switch "..tostring(sw.power_switch_state).." station "..sum(a).."/"..#a*100 .." home "..sum(h).."/"..#h*100 .." coal drills "..cd..": "..cs.."coal to station "..coal.." solar "..s.count_entities_filtered{name="solar-panel",force="player"})
