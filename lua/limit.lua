-- limit.lua X Y ITEM N: a hand's logistic condition, as a player sets it in its window
local a = ARGS.words
local x, y, item, n = tonumber(a[1]), tonumber(a[2]), a[3], tonumber(a[4])
local e = game.surfaces.nauvis.find_entities_filtered{type="inserter", position={x+.5,y+.5}, radius=0.3}[1]
if not e then rcon.print("no hand at "..x..","..y) return end
local b = e.get_or_create_control_behavior()
b.connect_to_logistic_network = true
b.logistic_condition = {first_signal={type="item", name=item}, comparator="<", constant=n}
rcon.print("hand "..x..","..y.." "..item.." < "..n)
