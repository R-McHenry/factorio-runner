-- orders ruins and rocks out, as a player's deconstruction planner would: ARGS X0,Y0,X1,Y1 [keep=NAME-PATTERN] [only=NAME-PATTERN]
local a,b,c,d = ARGS.words[1]:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)') local n, v = 0, 0
for _, e in pairs(game.surfaces.fulgora.find_entities_filtered{area = {{a, b}, {c, d}}, type = {'simple-entity', 'lightning-attractor', 'cliff'}}) do
  if (e.name:find('ruin') or e.name:find('rock') or e.name:find('fulgurite')) and not (ARGS.kv.keep and e.name:find(ARGS.kv.keep, 1, true)) and (not ARGS.kv.only or e.name:find(ARGS.kv.only, 1, true)) then
    if e.order_deconstruction(game.forces.player) then n = n + 1 end end end
rcon.print(n .. ' ordered out')
