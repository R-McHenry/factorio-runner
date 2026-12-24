-- the rod maker's chest on Fulgora ordered taken up, so that the spider's robots bring the rods into its trunk. ARGS X,Y
local s = game.surfaces.fulgora local x, y = ARGS.words[1]:match("(-?%d+),(-?%d+)") local e = s.find_entities_filtered{name = "passive-provider-chest", position = {x + .5, y + .5}}[1]
if e then rcon.print("chest holds " .. serpent.line(e.get_inventory(1).get_contents())) if not e.get_inventory(1).is_empty() then e.order_deconstruction("player") end else rcon.print("no chest") end
