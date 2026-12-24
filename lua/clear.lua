-- Robots take down what nature put there (trees, plants, rocks, loose items) and nothing of ours, as a player's decon planner with a filter. ARGS on=SURFACE box=x,y,x2,y2 [only=NAME]
local k=ARGS.kv local b={} for v in k.box:gmatch("[^,]+") do b[#b+1]=tonumber(v) end local s=game.surfaces[k.on or "nauvis"] local n=0
for _,e in pairs(s.find_entities_filtered{area={{b[1],b[2]},{b[3],b[4]}},type=(not k.only) and {"tree","plant","simple-entity","item-entity"} or nil,name=k.only}) do if e.force.name=="neutral" and e.minable and not e.to_be_deconstructed() then e.order_deconstruction("player") n=n+1 end end
rcon.print(n.." marked")
