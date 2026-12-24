-- enemies near what we own (by 32-cell squares), the nearest nests by bearing, and turrets by square with their rounds
local s=game.surfaces.nauvis local b={} for _,e in pairs(s.find_entities_filtered{force="enemy",type="unit",area={{-250,-300},{350,330}}}) do local k=math.floor(e.position.x/32)*32 ..","..math.floor(e.position.y/32)*32 b[k]=(b[k] or 0)+1 end
local l={} for k,v in pairs(b) do if v>7 then l[#l+1]=k.."="..v end end rcon.print("units "..table.concat(l," "))
b={} for _,e in pairs(s.find_entities_filtered{force="enemy",type={"unit-spawner"},area={{-300,-350},{450,400}}}) do local k=math.floor(e.position.x/64)*64 ..","..math.floor(e.position.y/64)*64 b[k]=(b[k] or 0)+1 end
l={} for k,v in pairs(b) do l[#l+1]=k.."="..v end rcon.print("nests "..table.concat(l," "))
b={} for _,e in pairs(s.find_entities_filtered{name={"gun-turret"}}) do local k=math.floor(e.position.x/32)*32 ..","..math.floor(e.position.y/32)*32 b[k]=b[k] or {0,0} b[k][1]=b[k][1]+1 b[k][2]=b[k][2]+e.get_inventory(1).get_item_count() end
l={} for k,v in pairs(b) do l[#l+1]=k.."="..v[1]..":"..v[2] end rcon.print("guns "..table.concat(l," "))
