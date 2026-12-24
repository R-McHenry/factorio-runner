-- Every rocket silo takes requests from platforms by itself (the switch in its window): the starter pack and later all cargo.
local n=0 for _,s in pairs(game.surfaces) do for _,r in pairs(s.find_entities_filtered{type="rocket-silo"}) do if not r.use_transitional_requests then r.use_transitional_requests=true n=n+1 end end end rcon.print("switched on "..n)
