-- gives up what is only drawn: takes the ghosts out of a box. ARGS: X0 Y0 X1 Y1
local w, n = ARGS.words, 0
for _, e in pairs(game.surfaces.vulcanus.find_entities_filtered{type = 'entity-ghost', area = {{tonumber(w[1]), tonumber(w[2])}, {tonumber(w[3]), tonumber(w[4])}}}) do e.destroy() n = n + 1 end rcon.print(n .. ' ghosts gone')
