-- the spidertron walks to X,Y (a remote's order); its own robots build from its trunk what stands as a ghost there
local s=game.surfaces.nauvis.find_entities_filtered{name="spidertron"}[1] s.autopilot_destination={tonumber(ARGS.words[1]),tonumber(ARGS.words[2])} rcon.print("going")
