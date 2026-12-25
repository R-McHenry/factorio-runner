-- all of mine in a box: on= box=
local x0,y0,x1,y1=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local o={}
for _,e in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{area={{x0,y0},{x1,y1}},force="player"}) do o[#o+1]=e.name.."@"..e.position.x..","..e.position.y.." d"..e.direction end table.sort(o) rcon.print(table.concat(o,"\n"))
