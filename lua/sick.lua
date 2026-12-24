-- every machine that is not at work, by name and what it says; and the power
local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local s=game.surfaces.nauvis local c={}
for _,e in pairs(s.find_entities_filtered{force="player"}) do local t=e.type if e.status and t~="transport-belt" and t~="electric-pole" and t~="inserter" and t~="logistic-container" and t~="pipe" and t~="logistic-robot" and t~="construction-robot" then local k=e.name.." "..N[e.status] c[k]=c[k] or {0,""} c[k][1]=c[k][1]+1 c[k][2]=c[k][2]..(#c[k][2]<40 and " "..math.floor(e.position.x)..","..math.floor(e.position.y) or "") end end
local o={} for k,v in pairs(c) do o[#o+1]=v[1].." "..k..v[2] end table.sort(o)
for _,n in pairs{"nuclear-reactor","heat-exchanger","steam-turbine"} do for _,e in pairs(s.find_entities_filtered{name=n}) do local f="" for _,v in pairs(e.get_fluid_contents and e.get_fluid_contents() or {}) do f=f.." "..math.floor(v) end o[#o+1]=n.." temp "..tostring(e.temperature and math.floor(e.temperature))..f end end
rcon.print(table.concat(o,"\n"))
