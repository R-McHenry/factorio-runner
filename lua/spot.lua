-- free places for an entity in a box: on= name= box=x0,y0,x1,y1
local s=game.surfaces[ARGS.kv.on]; local x0,y0,x1,y1=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)")
local out={}
for y=y0,y1 do for x=x0,x1 do if s.can_place_entity{name=ARGS.kv.name,position={x+0,y+0},force="player",build_check_type=defines.build_check_type.manual} then out[#out+1]=x..","..y end end end
rcon.print(#out.." free: "..table.concat(out," "))
