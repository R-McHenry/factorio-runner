-- the edge of the damage: units near, turrets and their rounds, nests by distance to the base's pieces
local s=game.surfaces.nauvis
local b={} for _,u in pairs(s.find_entities_filtered{type='unit',force='enemy'}) do local k=math.floor(u.position.x/32)..','..math.floor(u.position.y/32) b[k]=(b[k] or 0)+1 end local t={} for k,n in pairs(b) do t[#t+1]={k,n} end table.sort(t,function(a,c) return a[2]>c[2] end) for i=1,math.min(10,#t) do rcon.print('units '..t[i][1]..' '..t[i][2]) end
for _,e in pairs(s.find_entities_filtered{type='ammo-turret'}) do rcon.print('T '..math.floor(e.position.x)..','..math.floor(e.position.y)..' rounds '..e.get_item_count('firearm-magazine')..' kills '..e.kills) end
