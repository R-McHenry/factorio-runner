-- after a battle: the dead demolisher's segments (tungsten ore) and every gun are ordered out. ARGS X0 Y0 X1 Y1 [guns=no]
local w, n, g = ARGS.words, 0, 0 local a = {{tonumber(w[1]), tonumber(w[2])}, {tonumber(w[3]), tonumber(w[4])}} local s, f = game.surfaces.vulcanus, game.forces.player
for _, e in pairs(s.find_entities_filtered{area = a, type = 'simple-entity'}) do if e.name:find('demolisher%-corpse') then e.order_deconstruction(f) n = n + 1 end end
if ARGS.kv.guns ~= 'no' then for _, e in pairs(s.find_entities_filtered{area = a, name = 'gun-turret'}) do e.order_deconstruction(f) g = g + 1 end for _, e in pairs(s.find_entities_filtered{area = a, ghost_name = 'gun-turret'}) do e.destroy() end end
rcon.print('segments ' .. n .. ' guns ' .. g)
