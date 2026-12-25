-- patches of a resource by chunk: on= name=
local a={} for _,e in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{name=ARGS.kv.name}) do local k=math.floor(e.position.x/32)*32 ..","..math.floor(e.position.y/32)*32 a[k]=(a[k] or 0)+e.amount end for k,q in pairs(a) do rcon.print(k.." "..math.floor(q/1000).."k") end
