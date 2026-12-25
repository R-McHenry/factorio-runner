-- machines of a surface with one of the given recipes, and the hands beside them, marked for the robots to take home. ARGS SURFACE RECIPE ...
local s=game.surfaces[ARGS.words[1]] local w={} for i=2,#ARGS.words do w[ARGS.words[i]]=true end local n,h=0,0
for _,e in pairs(s.find_entities_filtered{name="assembling-machine-2",force="player"}) do local r=e.get_recipe() if r and w[r.name] and e.position.y<-15 and e.position.y>-23 then e.order_deconstruction("player") n=n+1
 for _,i in pairs(s.find_entities_filtered{type="inserter",area={{e.position.x-1.6,e.position.y-3},{e.position.x+1.6,e.position.y+3}}}) do local a,b=i.drop_target,i.pickup_target if a==e or b==e then i.order_deconstruction("player") h=h+1 end end end end rcon.print("machines "..n.." hands "..h)
