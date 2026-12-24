-- tungsten in the ground: patches by chunk, free or a worm's, with the distance from the base
local s=game.planets.vulcanus.surface local own={} for _,z in pairs(s.get_territories()) do for _,c in pairs(z.get_chunks()) do own[c.x..','..c.y]=#z.get_segmented_units()>0 and z.get_segmented_units()[1].prototype.name or 'empty' end end
local g={} for _,r in pairs(s.find_entities_filtered{name='tungsten-ore'}) do local k=math.floor(r.position.x/32)..','..math.floor(r.position.y/32) g[k]=g[k] or {n=0,a=0} g[k].n=g[k].n+1 g[k].a=g[k].a+r.amount end
for k,v in pairs(g) do rcon.print(k..' tiles '..v.n..' ore '..v.a..' '..(own[k] or 'free')) end
local n=0 for _ in pairs(own) do n=n+1 end local c=0 for ch in s.get_chunks() do c=c+1 end rcon.print('owned chunks '..n..' of '..c)
