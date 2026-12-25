-- on= at=x,y;x,y: gun turret ghosts at the named places
local s=game.surfaces[ARGS.kv.on] local n=0 for x,y in ARGS.kv.at:gmatch("(-?%d+),(-?%d+)") do local p={tonumber(x),tonumber(y)} if s.can_place_entity{name="gun-turret",position=p,force="player"} then s.create_entity{name="entity-ghost",inner_name="gun-turret",position=p,force="player"} n=n+1 end end rcon.print("ghosts "..n)
