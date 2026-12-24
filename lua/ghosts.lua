-- ghosts and things ordered out, per surface, with the first few places
for _, s in pairs(game.surfaces) do local g, m = s.find_entities_filtered{type = "entity-ghost"}, {} local n = {} for i, e in pairs(g) do n[e.ghost_name] = (n[e.ghost_name] or 0) + 1 if i <= 8 then m[#m+1] = e.ghost_name .. "@" .. math.floor(e.position.x) .. "," .. math.floor(e.position.y) end end
if #g > 0 then rcon.print(s.name .. " " .. serpent.line(n) .. " " .. table.concat(m, " ")) end end
rcon.print("marked " .. game.surfaces.nauvis.count_entities_filtered{to_be_deconstructed = true})
