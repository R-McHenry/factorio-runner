-- mines.lua: mining drills by ore and 32-tile box: working/all and what is left under them
local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local T={}
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="electric-mining-drill",force="player"}) do local t=e.mining_target local k=(t and t.name or "none").." "..math.floor(e.position.x/32)*32 ..","..math.floor(e.position.y/32)*32 T[k]=T[k] or {0,0,0} T[k][1]=T[k][1]+1 if e.status==defines.entity_status.working then T[k][2]=T[k][2]+1 end
 for _,r in pairs(e.surface.find_entities_filtered{type="resource",area={{e.position.x-2.5,e.position.y-2.5},{e.position.x+2.5,e.position.y+2.5}}}) do T[k][3]=T[k][3]+r.amount end end
local o={} for k,v in pairs(T) do o[#o+1]=string.format("%s %d/%d %dk",k,v[2],v[1],v[3]/1000) end table.sort(o) rcon.print(table.concat(o,"\n"))
