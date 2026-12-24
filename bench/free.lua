-- bench only: every technology, a platform by script
local f = game.forces.player f.research_all_technologies()
local p = f.create_space_platform{name = ARGS.kv.name, planet = "nauvis", starter_pack = "space-platform-starter-pack"}
p.apply_starter_pack() rcon.print(p.surface.name)
