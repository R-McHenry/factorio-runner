local s=game.surfaces.nauvis local o={} local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
for _,e in pairs(s.find_entities_filtered{name={'boiler','offshore-pump','heat-exchanger'}}) do local f=e.get_fuel_inventory and e.get_fuel_inventory() o[#o+1]=e.name:sub(1,6)..e.position.x..','..e.position.y..' '..N[e.status]..' '..(f and serpent.line(f.get_contents()):gsub('quality = "normal"',''):sub(1,60) or '')..' w'..math.floor(e.get_fluid_count('water')) end
local c={} for _,e in pairs(s.find_entities_filtered{type='electric-pole'}) do local n=e.electric_network_id or 0 c[n]=(c[n] or 0)+1 end o[#o+1]=serpent.line(c)
o[#o+1]='enemy near home '..s.count_entities_filtered{force='enemy',type='unit',area={{-60,-90},{200,100}}}
o[#o+1]='time '..game.tick
rcon.print(table.concat(o,'\n'))
