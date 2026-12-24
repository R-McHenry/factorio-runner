-- a ship's schedule and state. ARGS x
for _, p in pairs(game.forces.player.platforms) do rcon.print(p.name .. " state " .. p.state .. " speed " .. p.speed .. " paused " .. tostring(p.paused) .. " " .. serpent.line(p.schedule) .. " at " .. tostring(p.space_location and p.space_location.name) .. " dist " .. tostring(p.distance))
  for _, e in pairs(p.surface and p.surface.find_entities_filtered{type = "thruster"} or {}) do rcon.print("thruster " .. e.status .. " " .. serpent.line(e.get_fluid_contents())) end end
rcon.print(serpent.line(defines.space_platform_state))
