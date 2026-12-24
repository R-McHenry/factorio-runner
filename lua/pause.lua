-- research=off|on: the labs wait, so the circuits go to the workshops
local f=game.forces.player if ARGS.kv.research=='off' then f.disable_research() else f.enable_research() end rcon.print('research '..tostring(f.research_enabled))
