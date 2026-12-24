-- how full the big fluid systems are, by fluid
local s=game.surfaces.nauvis local t={} for _,e in pairs(s.find_entities_filtered{type={'storage-tank','oil-refinery','chemical-plant'},force='player'}) do for i=1,#e.fluidbox do local f=e.fluidbox[i] if f then local k=f.name t[k]=t[k] or {n=0,a=0,c=0} t[k].n=t[k].n+1 t[k].a=t[k].a+f.amount t[k].c=t[k].c+e.fluidbox.get_capacity(i) end end end
for k,v in pairs(t) do rcon.print(k..' '..math.floor(v.a)..'/'..math.floor(v.c)..' in '..v.n) end
for _,e in pairs(s.find_entities_filtered{name='pumpjack'}) do rcon.print('jack '..e.position.x..','..e.position.y..' '..e.status..' '..(e.mining_target and math.floor(e.mining_target.amount/3000)..'%' or '')) end
