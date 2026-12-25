local s=game.surfaces.nauvis local o={} local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
local c={} for _,e in pairs(s.find_entities_filtered{force='player',type={'assembling-machine','mining-drill','lab','inserter','furnace'}}) do local k=N[e.status] c[k]=(c[k] or 0)+1 end o[#o+1]=serpent.line(c)
for _,e in pairs(s.find_entities_filtered{name={'boiler','steam-engine','steam-turbine'}}) do local f=e.type=='boiler' and e.get_fuel_inventory().get_contents() o[#o+1]=e.name:sub(1,9)..e.position.x..','..e.position.y..' '..N[e.status]..' '..(f and serpent.line(f):gsub(', quality = "normal"','') or 'st'..math.floor(e.get_fluid_count())) end
local e=s.find_entities_filtered{type='solar-panel'}[1] o[#o+1]='solar gives '..''..' day '..string.format('%.2f',s.daytime)
local c={} for _,b in pairs(s.find_entities_filtered{type='transport-belt',area={{4,46},{35,48}}}) do for q=1,2 do for _,i in pairs(b.get_transport_line(q).get_contents()) do local k=b.position.y..i.name..q c[k]=(c[k] or 0)+i.count end end end o[#o+1]=serpent.line(c)
rcon.print(table.concat(o,'\n'))
