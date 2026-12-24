-- take back a deconstruction order. ARGS x x0,y0,x1,y1
for _, w in ipairs(ARGS.words) do local a, b, c, d = w:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") if a then local n = 0
  for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{to_be_deconstructed = true, area = {{a, b}, {c, d}}}) do e.cancel_deconstruction("player") n = n + 1 end rcon.print(n .. " kept") end end
