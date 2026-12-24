-- the drills: working, stopped, with how much ore left under them
local s=game.surfaces.nauvis local g={}
for _,d in pairs(s.find_entities_filtered{type="mining-drill"}) do local p=d.position local a=0 local n="none" for _,o in pairs(s.find_entities_filtered{type="resource",position=p,radius=3.5}) do if o.name~="crude-oil" then a=a+o.amount n=o.name end end local k=n.." x"..math.floor(p.x/7)*7 g[k]=g[k] or {n=0,ore=0,low=1e9,idle=0} local r=g[k] r.n=r.n+1 r.ore=r.ore+a r.low=math.min(r.low,a) if d.status==defines.entity_status.no_minable_resources then r.idle=r.idle+1 end end
for k,r in pairs(g) do rcon.print(k.." drills "..r.n.." dry "..r.idle.." ore about "..math.floor(r.ore/1000).."k least "..r.low) end
