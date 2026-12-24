-- The deconstruction planner over a box, for the base's own robots: words NAME... X0,Y0,X1,Y1
local n,names,b=0,{},nil for _,w in pairs(ARGS.words) do local a,c,d,e=w:match("^(-?%d+),(-?%d+),(-?%d+),(-?%d+)$") if a then b={{tonumber(a),tonumber(c)},{tonumber(d),tonumber(e)}} else names[#names+1]=w end end
for _,q in pairs(game.surfaces.gleba.find_entities_filtered{name=names,area=b}) do if not q.to_be_deconstructed() and q.order_deconstruction("player") then n=n+1 end end rcon.print(n.." ordered out")
