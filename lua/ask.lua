-- the hub of a platform asks by itself: ARGS hub=NAME [from=fulgora] ITEM=COUNT:LEAST ... (the list replaces the one before)
local kv = ARGS.kv
for _, p in pairs(game.forces.player.platforms) do if p.name == kv.hub and p.hub then
  local L, sec = p.hub.get_logistic_sections() for _, s in pairs(L.sections) do if s.group == "ask-" .. kv.hub then sec = s end end sec = sec or L.add_section("ask-" .. kv.hub)
  for i = sec.filters_count, 1, -1 do sec.clear_slot(i) end local i, o = 0, {}
  for k, v in pairs(kv) do if prototypes.item[k] then i = i + 1 local a, b = v:match("(%d+):?(%d*)") sec.set_slot(i, {value = {type = "item", name = k, quality = "normal", comparator = "="}, min = tonumber(a), import_from = kv.from or "fulgora", minimum_delivery_count = tonumber(b) or 1}) o[#o + 1] = k .. " " .. v end end
  rcon.print(kv.hub .. " asks for " .. table.concat(o, ", ")) end end
