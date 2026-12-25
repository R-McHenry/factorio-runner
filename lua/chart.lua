-- a chart of what can take a small thing: on= box= ; . free, # taken or sea, o ghost, x scrap ore
local s=game.surfaces[ARGS.kv.on]; local x0,y0,x1,y1=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)")
local g={} for _,e in pairs(s.find_entities_filtered{name="entity-ghost",force="player"}) do local b=e.bounding_box for x=math.floor(b.left_top.x),math.ceil(b.right_bottom.x)-1 do for y=math.floor(b.left_top.y),math.ceil(b.right_bottom.y)-1 do g[x..","..y]=true end end end
for y=y0,y1 do local r={} for x=x0,x1 do r[#r+1]=g[x..","..y] and "o" or (s.can_place_entity{name="iron-chest",position={x+0.5,y+0.5},force="player",build_check_type=defines.build_check_type.manual} and "." or "#") end rcon.print(string.format("%5d ",y)..table.concat(r)) end
