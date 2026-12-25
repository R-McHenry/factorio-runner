-- the collectors: what they hold, their filters; "set" makes the middle one take metal only. ARGS x [set]
for _, p in pairs(game.forces.player.platforms) do if p.name == (ARGS.kv.name or "ship") then for _, e in pairs(p.surface.find_entities_filtered{type = "asteroid-collector"}) do local o = {} for i = 1, 3 do local v = e.get_inventory(i) if v then for _, q in pairs(v.get_contents()) do o[#o + 1] = i .. ":" .. q.name .. q.count end end end
 rcon.print(e.position.x .. " slots " .. tostring(e.filter_slot_count) .. " " .. table.concat(o, " "))
 if ARGS.words[2] == "set" and e.position.x == -15.5 then rcon.print("set " .. tostring(pcall(function() e.set_filter(1, "metallic-asteroid-chunk") end))) end
 local ok, f = pcall(function() return e.get_filter(1) end) rcon.print(tostring(ok) .. " " .. serpent.line(f)) end end end
