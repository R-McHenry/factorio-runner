-- every wish of a platform's hub taken back, so that the silo's next rocket stands empty for the spidertron. ARGS name=P
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name and p.hub then for _, q in pairs(p.hub.get_logistic_sections().sections) do if q.is_manual then for i = q.filters_count, 1, -1 do q.clear_slot(i) end end end rcon.print("cleared") end end
