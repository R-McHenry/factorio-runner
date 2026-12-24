-- ore patches of a surface by flood over chunks: surface=NAME
local s=game.surfaces[ARGS.kv.surface] local o={} local seen={} local B={}
for _,e in pairs(s.find_entities_filtered{type="resource"}) do local k=e.name..":"..math.floor(e.position.x/32)..","..math.floor(e.position.y/32) local b=B[k] or {n=e.name,x0=1e9,y0=1e9,x1=-1e9,y1=-1e9,a=0,c=0} b.x0=math.min(b.x0,e.position.x) b.x1=math.max(b.x1,e.position.x) b.y0=math.min(b.y0,e.position.y) b.y1=math.max(b.y1,e.position.y) b.a=b.a+e.amount b.c=b.c+1 B[k]=b end
local L={} for _,b in pairs(B) do L[#L+1]=b end local merged=true while merged do merged=false for i=1,#L do for j=#L,i+1,-1 do local a,b=L[i],L[j] if a.n==b.n and a.x0<=b.x1+4 and b.x0<=a.x1+4 and a.y0<=b.y1+4 and b.y0<=a.y1+4 then a.x0=math.min(a.x0,b.x0) a.x1=math.max(a.x1,b.x1) a.y0=math.min(a.y0,b.y0) a.y1=math.max(a.y1,b.y1) a.a=a.a+b.a a.c=a.c+b.c table.remove(L,j) merged=true end end end end
table.sort(L,function(a,b) return a.x0*a.x0+a.y0*a.y0<b.x0*b.x0+b.y0*b.y0 end)
for _,b in pairs(L) do o[#o+1]=string.format("%s %d,%d..%d,%d %dk %d",b.n,b.x0,b.y0,b.x1,b.y1,b.a/1000,b.c) end rcon.print(table.concat(o,"\n"))
