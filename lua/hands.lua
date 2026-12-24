-- the hands of a box: what each holds, from and to. ARGS x0,y0,x1,y1
local a = {} for n in ARGS.words[1]:gsub("_", "-"):gmatch("-?%d+") do a[#a+1] = tonumber(n) end
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{a[1],a[2]},{a[3]+1,a[4]+1}}, type="inserter"}) do
 local p, d = e.pickup_position, e.drop_position local t = e.drop_target local s = e.pickup_target
 local st = "" for k, v in pairs(defines.entity_status) do if v == e.status then st = k end end
 rcon.print(string.format("%d,%d %s from %d,%d %s to %d,%d %s holds %s %s", math.floor(e.position.x), math.floor(e.position.y), e.name:sub(1,4), math.floor(p.x), math.floor(p.y), s and s.name or "-", math.floor(d.x), math.floor(d.y), t and t.name or "-", e.held_stack.valid_for_read and e.held_stack.name or "-", st)) end
