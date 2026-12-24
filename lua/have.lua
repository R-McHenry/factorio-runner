-- Prints one number: how many ITEM the hold has, or with made:ITEM how many were ever made. ARGS go ITEM
local w=ARGS.words[2] local h for _,p in pairs(game.forces.player.platforms) do h=h or p.hub end local m=w:match("^made:(.+)")
rcon.print(m and game.forces.player.get_item_production_statistics(h.surface).get_input_count(m) or h.get_item_count(w))
