-- the home pad keeps no magazines or chunks: robots carry them to the storage chests
local e = game.surfaces.nauvis.find_entities_filtered{type = "cargo-landing-pad"}[1] local L = e.get_logistic_sections() local sec for _, x in pairs(L.sections) do if x.group == "padout" then sec = x end end sec = sec or L.add_section("padout")
for i, n in pairs{"firearm-magazine", "carbonic-asteroid-chunk", "transport-belt", "steel-plate"} do sec.set_slot(i, {value = {type = "item", name = n, quality = "normal", comparator = "="}, min = 0, max = 0}) end rcon.print("pad sheds")
