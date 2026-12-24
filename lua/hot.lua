-- hot.lua: where the turrets kill: kills by 32-tile box, turrets there
local T={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={"electric-turret","ammo-turret"},force="player"}) do local k=math.floor(e.position.x/40)*40 ..","..math.floor(e.position.y/40)*40 T[k]=T[k] or {0,0} T[k][1]=T[k][1]+e.kills T[k][2]=T[k][2]+1 end
local o={} for k,v in pairs(T) do o[#o+1]=k.." kills "..v[1].." turrets "..v[2] end table.sort(o,function(a,b) return tonumber(a:match("kills (%d+)"))>tonumber(b:match("kills (%d+)")) end) rcon.print(table.concat(o,"\n",1,math.min(#o,16)))
