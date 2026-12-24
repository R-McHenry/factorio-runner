-- prio.lua X,Y left|right|none ...: the output priority of the splitter on that tile
local w=ARGS.words for i=1,#w,2 do local x,y=w[i]:match("(-?%d+),(-?%d+)") for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type="splitter",position={x+.5,y+.5}}) do e.splitter_output_priority=w[i+1] rcon.print(e.name.." "..e.position.x..","..e.position.y.." "..e.splitter_output_priority) end end
