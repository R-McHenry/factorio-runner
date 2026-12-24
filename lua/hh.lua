-- hands in a box: held, status, filters now. ARGS x0,y0,x1,y1
local s = game.surfaces.nauvis local a, b, c, d = ARGS.words[1]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local n = {} for k, v in pairs(defines.entity_status) do n[v] = k end
for _, e in pairs(s.find_entities_filtered{type = "inserter", area = {{a, b}, {c, d}}}) do local o = {} for i = 1, e.filter_slot_count do local f = e.get_filter(i) if f then o[#o + 1] = type(f.name) == "string" and f.name or f.name.name end end
 rcon.print(math.floor(e.position.x) .. "," .. math.floor(e.position.y) .. " " .. n[e.status] .. " holds " .. (e.held_stack.valid_for_read and e.held_stack.name .. e.held_stack.count or "-") .. " filters " .. table.concat(o, " ")) end
