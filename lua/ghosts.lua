local s=game.surfaces.nauvis local t={}
for _,g in pairs(s.find_entities_filtered{type='entity-ghost'}) do local k=math.floor(g.position.x/32)*32 ..','..math.floor(g.position.y/32)*32 t[k]=(t[k] or 0)+1 end
local o={} for k,v in pairs(t) do o[#o+1]=k..'='..v end rcon.print(table.concat(o,'  '))
local d=s.count_entities_filtered{to_be_deconstructed=true} rcon.print('to take up '..d)
