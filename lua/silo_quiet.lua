-- a silo that sends nothing by itself: for one lost gun it sent a whole rocket of fifty. on= x= y=
local kv=ARGS.kv local s=game.surfaces[kv.on].find_entities_filtered{type="rocket-silo",position={tonumber(kv.x),tonumber(kv.y)},radius=2}[1] s.use_transitional_requests=false rcon.print("sends only what is loaded")
