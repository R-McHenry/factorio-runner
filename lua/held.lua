-- the bare hub's gate: once platform NAME holds everything it asks for and the spidertron, one iron chest's worth of nothing is made: it only says so, and lays the floor's ghosts (FLOOR=1 on the first time)
local kv=ARGS.kv for _,p in pairs(game.forces.player.platforms) do if p.name==kv.name and p.hub then local h=p.hub.get_inventory(defines.inventory.hub_main) local miss={}
 for _,sec in pairs(p.hub.get_logistic_sections().sections) do for _,f in pairs(sec.filters) do if f.value and h.get_item_count(f.value.name)<f.min then miss[#miss+1]=f.value.name..' '..h.get_item_count(f.value.name)..'/'..f.min end end end
 if h.get_item_count('spidertron')<1 then miss[#miss+1]='spidertron' end
 rcon.print((#miss==0 and 'HELD ' or 'waits ')..'hp '..math.floor(p.hub.health)..' free '..h.count_empty_stacks()..' '..table.concat(miss,', ')) end end
