-- the rocks of Vulcanus that hold tungsten ore, by 40-tile square, on charted land: x,y count, and the lava share under the square's middle
local s=game.surfaces.vulcanus local c={} local kinds={}
for _,e in pairs(s.find_entities_filtered{type="simple-entity"}) do local m=e.prototype.mineable_properties local t=0 for _,q in pairs(m.products or {}) do if q.name=="tungsten-ore" then t=((q.amount_min or q.amount or 0)+(q.amount_max or q.amount or 0))/2 end end
 if t>0 then kinds[e.name]=t local k=math.floor(e.position.x/40)*40+20 ..","..math.floor(e.position.y/40)*40+20 c[k]=(c[k] or 0)+t end end
rcon.print(serpent.line(kinds)) local o={} for k,v in pairs(c) do o[#o+1]={k,v} end table.sort(o,function(a,b) return a[2]>b[2] end) local l={} for i=1,math.min(60,#o) do l[i]=o[i][1].."="..math.floor(o[i][2]) end rcon.print(table.concat(l,"  "))
local n=0 for ch in s.get_chunks() do n=n+1 end rcon.print("chunks "..n)
