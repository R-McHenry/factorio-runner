-- bench only: what a second load of the ship would bring, put into the storage chests
local s = game.surfaces.vulcanus local C = s.find_entities_filtered{type = "logistic-container", name = "storage-chest"} local o = {}
for n, c in pairs{carbon = 800, ["refined-concrete"] = 100, ["steel-plate"] = 200, ["sulfuric-acid-barrel"] = 100, ["lubricant-barrel"] = 4, ["electronic-circuit"] = 150} do for _, k in pairs(C) do if c > 0 then c = c - k.insert{name = n, count = c} end end o[#o + 1] = n .. " left " .. c end rcon.print(table.concat(o, " "))
