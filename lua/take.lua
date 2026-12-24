-- Orders things on the ship taken down. ARGS x0= y0= x1= y1= name=
local s=game.surfaces["platform-1"] local k=ARGS.kv for _,e in pairs(s.find_entities_filtered{name=k.name,area={{k.x0,k.y0},{k.x1,k.y1}}}) do e.order_deconstruction("player") rcon.print("out "..e.name.." "..serpent.line(e.position)) end
