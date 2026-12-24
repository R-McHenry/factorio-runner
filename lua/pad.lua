-- what a planet's landing pad asks of the platform overhead. ARGS surface=S ITEM:N ...  (0 takes the wish back)
for _, p in pairs(game.surfaces[ARGS.kv.surface].find_entities_filtered{name = "cargo-landing-pad"}) do
  local pt = p.get_logistic_sections() local s for _, q in pairs(pt.sections) do if q.group == "" and q.is_manual then s = q end end
  s = s or pt.add_section() local at = {} for i = 1, s.filters_count do local f = s.get_slot(i) if f and f.value then at[f.value.name] = i end end local n = s.filters_count
  for _, w in ipairs(ARGS.words) do local k, c = w:match("^(%S+):(%d+)$") if k then local i = at[k] if not i then n = n + 1 i = n end
    if c == "0" then s.clear_slot(i) else s.set_slot(i, {value = {type = "item", name = k, quality = "normal", comparator = "="}, min = tonumber(c)}) end end end
  local t = {} for i = 1, s.filters_count do local f = s.get_slot(i) if f and f.value then t[#t + 1] = f.value.name .. " " .. tostring(f.min) end end rcon.print("pad asks " .. table.concat(t, ", ")) end
