-- bench only: a pump in the hold
for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then rcon.print(p.hub.insert{name = "pump", count = 1}) end end
