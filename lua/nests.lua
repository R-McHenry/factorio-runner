local s=game.surfaces.nauvis local t={}
for _,e in pairs(s.find_entities_filtered{type={"unit-spawner","turret"},force="enemy"}) do local k=math.floor(e.position.x/16)*16 ..","..math.floor(e.position.y/16)*16; t[k]=t[k] or {0,0} local i=e.type=="turret" and 2 or 1 t[k][i]=t[k][i]+1 end
local o={} for k,v in pairs(t) do o[#o+1]=k..":"..v[1].."s"..v[2].."w" end table.sort(o) rcon.print(table.concat(o,"  "))
