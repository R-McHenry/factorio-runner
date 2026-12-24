-- every tree of a box X0,Y0,X1,Y1 ordered out (the map view's deconstruction planner). ARGS X0,Y0,X1,Y1 [most=N]
local x0, y0, x1, y1 = ARGS.words[1]:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)')
local n, most = 0, tonumber(ARGS.kv.most or 120)
for _, t in pairs(game.surfaces.nauvis.find_entities_filtered{type = 'tree', area = {{tonumber(x0), tonumber(y0)}, {tonumber(x1), tonumber(y1)}}}) do
  if n < most and t.order_deconstruction('player') then n = n + 1 end
end
rcon.print(n .. ' trees ordered out')
