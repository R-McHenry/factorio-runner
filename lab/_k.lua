local s=game.surfaces.nauvis local o={}
local function g(t) for _,e in pairs(s.find_entities_filtered{name='entity-ghost',force='player',ghost_name=t}) do o[#o+1]=t:sub(1,8)..e.position.x..','..e.position.y end end
g('big-electric-pole') g('roboport') g('medium-electric-pole')
local nets={} for _,p in pairs(s.find_entities_filtered{type='electric-pole',area={{195,-80},{345,95}}}) do local n=p.electric_network_id or 0 local q=nets[n] or {c=0,x0=999,x1=-999,y0=999,y1=-999} q.c=q.c+1 q.x0=math.min(q.x0,p.position.x) q.x1=math.max(q.x1,p.position.x) q.y0=math.min(q.y0,p.position.y) q.y1=math.max(q.y1,p.position.y) nets[n]=q end
for n,q in pairs(nets) do o[#o+1]='\nNET'..n..' c'..q.c..' x'..q.x0..'..'..q.x1..' y'..q.y0..'..'..q.y1 end
local a=s.find_entities_filtered{name='roboport',force='player'}
for _,p in pairs(a) do if p.position.x>195 then local n=0 for _,e in pairs(s.find_entities_filtered{type='electric-pole',position=p.position,radius=12}) do n=n+1 end o[#o+1]=' port'..p.position.x..','..p.position.y..' poles near '..n end end
rcon.print(table.concat(o,' '))
