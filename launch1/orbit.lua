-- the silo's tick box: it asks the network for what platforms overhead want (off on a silo pasted from a layout)
local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="rocket-silo"}) do e.use_transitional_requests=true n=n+1 end
rcon.print("silos asking for platforms: "..n)
