-- the landing pads: where, what they hold. ARGS x
for _, s in pairs(game.surfaces) do for _, p in pairs(s.find_entities_filtered{name = "cargo-landing-pad"}) do rcon.print(s.name .. " pad " .. p.position.x .. "," .. p.position.y .. " " .. serpent.line(p.get_inventory(1).get_contents())) end end
for _, r in pairs(game.surfaces.nauvis.find_entities_filtered{type = "logistic-robot"}) do rcon.print("carrier " .. math.floor(r.position.x) .. "," .. math.floor(r.position.y) .. " " .. math.floor(r.energy / 1000) .. "kJ") end
