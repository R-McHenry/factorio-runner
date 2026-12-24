-- bench only: every technology, a platform by script
local f = game.forces.player f.research_all_technologies()
for _, n in pairs{"physical-projectile-damage", "weapon-shooting-speed", "stronger-explosives"} do for i = 3, 7 do local t = f.technologies[n .. "-" .. i] if t then t.researched = false end end end      -- as far as the real run is
local p = f.create_space_platform{name = ARGS.kv.name, planet = "nauvis", starter_pack = "space-platform-starter-pack"}
p.apply_starter_pack() rcon.print(p.surface.name)
