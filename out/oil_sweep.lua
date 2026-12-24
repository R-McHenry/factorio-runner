-- robots take up every pipe that is not the reactor's, so that the oil works can be piped afresh (written by make_all.py)
local keep, n = {}, 0 for _, c in pairs{"-10,-32","-11,-32","-12,-32","-12,-8","-13,-32","-14,-32","-15,-32","-16,-32","-17,-32","-18,-32","-19,-32","-20,-32","-21,-32","-22,-32","-23,-32","-24,-32","-25,-32","-26,-32","-27,-32","-28,-32","-29,-32","-30,-32","-31,-32","-32,-32","-33,-32","-8,-10","-8,-11","-8,-12","-8,-13","-8,-14","-8,-15","-8,-16","-8,-17","-8,-18","-8,-19","-8,-20","-8,-21","-8,-22","-8,-23","-8,-24","-8,-25","-8,-26","-8,-27","-8,-28","-8,-29","-8,-30","-8,-31","-8,-32","-8,-8","-8,-9","-9,-32"} do keep[c] = true end
local s = game.surfaces.nauvis
for _, e in pairs(s.find_entities_filtered{force = "player", type = {"pipe", "pipe-to-ground"}}) do if not keep[math.floor(e.position.x) .. "," .. math.floor(e.position.y)] then e.order_deconstruction("player") n = n + 1 end end
for _, e in pairs(s.find_entities_filtered{type = "entity-ghost", ghost_type = {"pipe", "pipe-to-ground"}}) do e.destroy() end
rcon.print(n .. " pipes to take up")
