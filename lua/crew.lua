-- the crew: robots by port network
for _, n in pairs(game.forces.player.logistic_networks.nauvis or {}) do rcon.print("net "..n.network_id..": ports "..#n.cells..", construction "..n.available_construction_robots.."/"..n.all_construction_robots..", logistic "..n.available_logistic_robots.."/"..n.all_logistic_robots) end
