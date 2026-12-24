local s=game.surfaces.fulgora
local w=ARGS and ARGS.words or {}
local a=_G.AREA or {-265,-45,-165,60}
local ab={['fulgoran-ruin-small']='r',['fulgoran-ruin-medium']='m',['fulgoran-ruin-big']='b',['fulgoran-ruin-huge']='h',['fulgoran-ruin-colossal']='H',['fulgoran-ruin-attractor']='A',['fulgoran-ruin-stonehenge']='n',['big-fulgora-rock']='k',fulgurite='f',['fulgurite-small']='f'}
local g={}
for y=a[2],a[4]-1 do g[y]={} for x=a[1],a[3]-1 do local t=s.get_tile(x,y) local c=','
 if t.collides_with('player') or t.name:find('ocean') then c='.' end g[y][x]=c end end
local amt=0
for _,e in pairs(s.find_entities_filtered{area={{a[1],a[2]},{a[3],a[4]}}}) do local b=e.bounding_box
 local c= e.name=='scrap' and 'S' or (e.type=='cliff' and 'C') or ab[e.name] or '?'
 if e.name=='scrap' then amt=amt+e.amount end
 for y=math.floor(b.left_top.y+0.05),math.ceil(b.right_bottom.y-0.05)-1 do for x=math.floor(b.left_top.x+0.05),math.ceil(b.right_bottom.x-0.05)-1 do if g[y] and g[y][x] then g[y][x]=c end end end end
local o={} local h='      ' for x=a[1],a[3]-1 do h=h..(x%10==0 and '|' or ' ') end o[1]=h..' first | at x='..(math.ceil(a[1]/10)*10)
for y=a[2],a[4]-1 do local r={} for x=a[1],a[3]-1 do r[#r+1]=g[y][x] end o[#o+1]=string.format('%5d ',y)..table.concat(r) end
rcon.print(table.concat(o,'\n')) rcon.print('scrap '..amt)
