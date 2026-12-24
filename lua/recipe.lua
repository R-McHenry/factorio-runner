-- every machine of a kind that has recipe A gets recipe B (what a player does with shift-click). ARGS: ENTITY A B
local n, a, b = ARGS.words[1], ARGS.words[2], ARGS.words[3] local k = 0
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{name = n, force = 'player'}) do local r = e.get_recipe() if r and r.name == a then e.set_recipe(b) k = k + 1 end end
rcon.print(k .. ' set to ' .. b)
