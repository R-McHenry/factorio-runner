-- groves within 420 of home and nests: clusters of 40 tiles with their fruit trees
local s=game.surfaces.gleba local hx,hy=112,2 local g={} for _,n in pairs{'yumako-tree','jellystem'} do for _,t in pairs(s.find_entities_filtered{name=n,position={hx,hy},radius=420}) do local k=n:sub(1,3)..' '..math.floor(t.position.x/40)*40+20 ..','..math.floor(t.position.y/40)*40+20 g[k]=(g[k] or 0)+1 end end
local o={} for k,v in pairs(g) do o[#o+1]=k..' x'..v end table.sort(o) rcon.print(table.concat(o,' | '))
for _,e in pairs(s.find_entities_filtered{type={'unit-spawner'},position={hx,hy},radius=450}) do rcon.print(e.name..' '..math.floor(e.position.x)..','..math.floor(e.position.y)..' at '..math.floor(math.sqrt((e.position.x-hx)^2+(e.position.y-hy)^2))) end
