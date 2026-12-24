local s=game.surfaces.nauvis local t={} for _,e in pairs(s.find_entities_filtered{force='enemy',type='unit'}) do local k=math.floor(e.position.x/32)*32 ..','..math.floor(e.position.y/32)*32 t[k]=(t[k] or 0)+1 end
local o={} for k,v in pairs(t) do o[#o+1]=k..'='..v end rcon.print('units '..table.concat(o,' '))
local n={} for _,e in pairs(s.find_entities_filtered{force='enemy',type={'unit-spawner'}}) do local k=math.floor(e.position.x/64)*64 ..','..math.floor(e.position.y/64)*64 n[k]=(n[k] or 0)+1 end
o={} for k,v in pairs(n) do o[#o+1]=k..'='..v end rcon.print('nests '..table.concat(o,' '))
o={} for _,g in pairs(s.find_entities_filtered{name='gun-turret'}) do local i=g.get_inventory(defines.inventory.turret_ammo) local c=i.get_contents()[1] o[#o+1]=math.floor(g.position.x)..','..math.floor(g.position.y)..':'..(c and (c.name:sub(1,1)..c.count) or '0') end rcon.print('guns '..table.concat(o,' '))
