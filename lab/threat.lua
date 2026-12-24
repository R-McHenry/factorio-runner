-- nests whose ground is smoked, by cluster; our turrets by cluster with rounds; what is damaged
local s=game.surfaces.nauvis local o={}
local cl={} for _,e in pairs(s.find_entities_filtered{type={"unit-spawner"}}) do local p=s.get_pollution(e.position) if p>0 then local hit for _,c in pairs(cl) do if math.abs(c.x-e.position.x)<40 and math.abs(c.y-e.position.y)<40 then hit=c end end if hit then hit.n=hit.n+1 hit.p=math.max(hit.p,p) else cl[#cl+1]={x=math.floor(e.position.x),y=math.floor(e.position.y),n=1,p=p} end end end
for _,c in pairs(cl) do o[#o+1]=string.format("nest %d,%d spawners %d smoke %.0f",c.x,c.y,c.n,c.p) end
local tl={} for _,e in pairs(s.find_entities_filtered{type="ammo-turret",force="player"}) do local hit for _,c in pairs(tl) do if math.abs(c.x-e.position.x)<16 and math.abs(c.y-e.position.y)<16 then hit=c end end local a=e.get_inventory(1).get_item_count() if hit then hit.n=hit.n+1 hit.a=hit.a+a else tl[#tl+1]={x=math.floor(e.position.x),y=math.floor(e.position.y),n=1,a=a} end end
for _,c in pairs(tl) do o[#o+1]=string.format("stand %d,%d turrets %d rounds %d",c.x,c.y,c.n,c.a) end
local u={} for _,e in pairs(s.find_entities_filtered{type="unit",force="enemy"}) do local k=math.floor(e.position.x/64)*64 ..","..math.floor(e.position.y/64)*64 u[k]=(u[k] or 0)+1 end o[#o+1]="units "..serpent.line(u)
rcon.print(table.concat(o,"\n"))
