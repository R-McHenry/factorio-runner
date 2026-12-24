-- everything of ours in a box but poles, roboports and the spider, ordered out. ARGS X0,Y0,X1,Y1
local a, b, c, d = ARGS.words[1]:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)') local n = 0
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{force = 'player', area = {{tonumber(a), tonumber(b)}, {tonumber(c) + 1, tonumber(d) + 1}}}) do
  if e.type ~= 'electric-pole' and e.type ~= 'roboport' and not e.type:find('spider') and not e.type:find('robot') and e.order_deconstruction('player') then n = n + 1 end
end
rcon.print(n .. ' ordered out')
