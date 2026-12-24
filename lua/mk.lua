-- what was made and used of some goods, in all.  mk.lua of=a,b
local st=game.forces.player.get_item_production_statistics(game.surfaces.nauvis) local o={} for n in ARGS.kv.of:gmatch("[^,]+") do o[#o+1]=n.." made "..st.get_input_count(n).." used "..st.get_output_count(n) end rcon.print(table.concat(o,"; "))
