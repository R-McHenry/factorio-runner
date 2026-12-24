-- reading only: what was made and used in all (items and fluids). ARGS: names, or nothing for all above 20
local f, s = game.forces.player, game.surfaces.vulcanus local st = f.get_item_production_statistics(s) local r = {}
for n, c in pairs(st.input_counts) do if c > 20 then r[#r + 1] = {n, c, st.output_counts[n] or 0} end end
table.sort(r, function(a, b) return a[2] > b[2] end) for _, x in ipairs(r) do rcon.print(string.format('%-28s made %6d used %6d', x[1], x[2], x[3])) end
