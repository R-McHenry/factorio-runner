-- a list set by hand in a platform's hub, as its own screen has it: hub=NAME [least=N] ITEM=N ... from Nauvis; hub=NAME alone clears it
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.hub and p.hub then
  local L, sec = p.hub.get_logistic_sections() for _, s in pairs(L.sections) do if s.group == "list-" .. ARGS.kv.hub then sec = s end end sec = sec or L.add_section("list-" .. ARGS.kv.hub)
  for i = sec.filters_count, 1, -1 do sec.clear_slot(i) end local i, o = 0, {}
  for k, v in pairs(ARGS.kv) do if prototypes.item[k] then i = i + 1 sec.set_slot(i, {value = {type = "item", name = k, quality = "normal", comparator = "="}, min = tonumber(v), import_from = ARGS.kv.from or "nauvis", minimum_delivery_count = tonumber(ARGS.kv.least or 1)}) o[#o + 1] = k .. " " .. v end end
  rcon.print(ARGS.kv.hub .. " asks for " .. (i == 0 and "nothing" or table.concat(o, ", "))) end end
