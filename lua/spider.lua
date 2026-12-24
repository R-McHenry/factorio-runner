-- reading only: where the spider is, and whether it is there. ARGS to=X,Y
local x, y = ARGS.kv.to:match('(-?%d+),(-?%d+)')
for _, e in pairs(game.surfaces.vulcanus.find_entities_filtered{type = 'spider-vehicle'}) do local p = e.position
  rcon.print(math.floor(p.x) .. ',' .. math.floor(p.y) .. ' health ' .. math.floor(e.health) .. ((math.abs(p.x - x) < 6 and math.abs(p.y - y) < 6) and ' there' or '')) end
