-- ghosts and builders, by 32-cell squares; `speed=N` sets the clock
if ARGS and ARGS.kv and ARGS.kv.speed then game.speed=tonumber(ARGS.kv.speed) end
local s=game.surfaces.nauvis local q={} for _,g in pairs(s.find_entities_filtered{name="entity-ghost"}) do local k=math.floor(g.position.x/32)*32 ..","..math.floor(g.position.y/32)*32 q[k]=q[k] or {} q[k][g.ghost_name]=(q[k][g.ghost_name] or 0)+1 end for k,v in pairs(q) do local near=s.count_entities_filtered{force="enemy",position={tonumber(k:match("^[^,]+"))+16,tonumber(k:match(",(.*)$"))+16},radius=40} rcon.print(k.." foes "..near.." "..serpent.line(v)) end
for _,r in pairs(s.find_entities_filtered{name="construction-robot"}) do rcon.print("builder "..math.floor(r.position.x)..","..math.floor(r.position.y)) end
for _,b in pairs(s.find_entities_filtered{name="boiler"}) do end
rcon.print("t"..game.tick.." speed "..game.speed.." foes in base "..s.count_entities_filtered{force="enemy",type="unit",area={{-170,-150},{190,150}}})
