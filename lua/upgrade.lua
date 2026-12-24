-- to=NAME x,y x,y ...: the machine on each cell marked for upgrade (robots bring the better one and take the old one away)
local ARGS=ARGS or {kv={},words={}} local s=game.surfaces.gleba local n=0
for _,w in pairs(ARGS.words) do local x,y=w:match("(-?%d+),(-?%d+)") if x then for _,e in pairs(s.find_entities_filtered{position={tonumber(x)+0.5,tonumber(y)+0.5},force="player"}) do if e.prototype.fast_replaceable_group==prototypes.entity[ARGS.kv.to].fast_replaceable_group and e.order_upgrade{target=ARGS.kv.to,force="player"} then n=n+1 end end end end rcon.print(n.." marked for "..ARGS.kv.to)
