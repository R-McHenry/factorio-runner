-- pole networks: size, whether anything feeds them, one pole of each
local s=game.surfaces.nauvis local N={}
for _,p in pairs(s.find_entities_filtered{type='electric-pole',force='player'}) do local i=p.electric_network_id or 0 N[i]=N[i] or {n=0} local k=N[i] k.n=k.n+1 k.x0=math.min(k.x0 or 1e9,p.position.x) k.x1=math.max(k.x1 or -1e9,p.position.x) k.y0=math.min(k.y0 or 1e9,p.position.y) k.y1=math.max(k.y1 or -1e9,p.position.y) end
for _,g in pairs(s.find_entities_filtered{type={'generator','solar-panel'},force='player'}) do local i=g.electric_network_id or 0 if N[i] then N[i].g=(N[i].g or 0)+1 end end
for i,k in pairs(N) do rcon.print(i..' poles '..k.n..' sources '..(k.g or 0)..' box '..k.x0..','..k.y0..' '..k.x1..','..k.y1) end
