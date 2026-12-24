-- nests and worms near a place, and the turrets there. ARGS: X Y R
local s=game.surfaces.nauvis local x,y,r=tonumber(ARGS.words[1]),tonumber(ARGS.words[2]),tonumber(ARGS.words[3])
local c={} for _,e in pairs(s.find_entities_filtered{force='enemy',type={'unit-spawner','turret'},position={x,y},radius=r}) do local k=math.floor(e.position.x/24)*24+12 ..','..math.floor(e.position.y/24)*24+12 c[k]=c[k] or {0,0,0} local i=e.type=='turret' and 2 or 1 c[k][i]=c[k][i]+1 if i==1 then c[k][3]=c[k][3]+(e.absorbed_pollution or 0) end end
for k,v in pairs(c) do rcon.print('nest '..k..' spawners '..v[1]..' worms '..v[2]) end
local t={} for _,e in pairs(s.find_entities_filtered{type='ammo-turret',position={x,y},radius=r}) do t[#t+1]=math.floor(e.position.x)..','..math.floor(e.position.y)..'('..e.kills..')' end rcon.print('turrets '..table.concat(t,' '))
