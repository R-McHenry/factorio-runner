-- foes.lua: enemies by 32-tile chunk, our guns and their rounds
local s=game.surfaces.nauvis local g={} local out={}
for _,e in pairs(s.find_entities_filtered{force="enemy"}) do local k=(e.type=="unit" and "unit" or e.type).." "..math.floor(e.position.x/32)*32 ..","..math.floor(e.position.y/32)*32 g[k]=(g[k] or 0)+1 end
for k,v in pairs(g) do out[#out+1]=k.."="..v end table.sort(out) rcon.print(table.concat(out,"  "))
out={} for _,t in pairs(s.find_entities_filtered{type="ammo-turret",force="player"}) do local n=0 for _,i in pairs(t.get_inventory(1).get_contents()) do n=n+i.count end out[#out+1]=t.position.x..","..t.position.y..":"..n..(t.kills>0 and " k"..t.kills or "") end rcon.print("guns "..table.concat(out,"  "))
rcon.print("evolution "..game.forces.enemy.get_evolution_factor(s))
