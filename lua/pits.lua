-- patches of an ore in 16-tile cells: on= ore= box=x0,y0,x1,y1; nets of machines in the way are not looked at
local kv=ARGS.kv local s=game.surfaces[kv.on] local x0,y0,x1,y1=kv.box:gsub('"',""):match("([%-%d]+),([%-%d]+),([%-%d]+),([%-%d]+)") local a={}
for _,o in pairs(s.find_entities_filtered{name=kv.ore,area={{tonumber(x0),tonumber(y0)},{tonumber(x1),tonumber(y1)}}}) do local k=math.floor(o.position.x/16)*16 ..","..math.floor(o.position.y/16)*16 a[k]=a[k] or {n=0,a=0} a[k].n=a[k].n+1 a[k].a=a[k].a+o.amount end
local o={} for k,v in pairs(a) do o[#o+1]={v.a,k.." tiles "..v.n.." ore "..v.a} end table.sort(o,function(p,q) return p[1]>q[1] end) for i=1,math.min(14,#o) do rcon.print(o[i][2]) end
