-- a box's furnaces: status counts, and crafted
local w = ARGS.words local a = {} for n in w[1]:gsub("_","-"):gmatch("-?%d+") do a[#a+1] = tonumber(n) end local st = {} for k, v in pairs(defines.entity_status) do st[v] = k end
local c = {} for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{a[1],a[2]},{a[3]+1,a[4]+1}}, type="furnace"}) do local k = e.name.." "..st[e.status] c[k] = (c[k] or 0)+1 end for k,v in pairs(c) do rcon.print(k.." "..v) end
