local s=game.surfaces.nauvis local o={} local A={{215,-110},{345,-10}}
local c={} for _,e in pairs(s.find_entities_filtered{type='entity-ghost',area=A}) do c[e.ghost_name]=(c[e.ghost_name] or 0)+1 end o[#o+1]='ghosts '..serpent.line(c)
local c={} for _,e in pairs(s.find_entities_filtered{force='player',area=A}) do if e.type~='entity-ghost' then c[e.name]=(c[e.name] or 0)+1 end end o[#o+1]='stand '..serpent.line(c)
local t={} for _,e in pairs(s.find_entities_filtered{name='flamethrower-turret',area=A}) do t[#t+1]=e.position.x..','..e.position.y..'='..math.floor(e.get_fluid_count()) end o[#o+1]='flame '..table.concat(t,' ')
local t={} for _,e in pairs(s.find_entities_filtered{name={'gun-turret'},area=A}) do t[#t+1]=e.position.x..','..e.position.y..'='..e.get_inventory(1).get_item_count() end o[#o+1]='gun '..table.concat(t,' ')
local t={} for _,e in pairs(s.find_entities_filtered{name={'laser-turret'},area=A}) do t[#t+1]=e.position.x..','..e.position.y..'='..math.floor(e.energy/1000) end o[#o+1]='laser '..table.concat(t,' ')
local t={} for _,e in pairs(s.find_entities_filtered{force='enemy',type='unit',area=A}) do t[#t+1]=e.name..' '..math.floor(e.position.x)..','..math.floor(e.position.y) end o[#o+1]='enemy '..#t..' '..table.concat(t,' ',1,math.min(#t,12))
local t={} for _,e in pairs(s.find_entities_filtered{name='electric-mining-drill',area=A}) do t[e.status]=(t[e.status] or 0)+1 end o[#o+1]='drills '..serpent.line(t)
rcon.print(table.concat(o,'\n'))
