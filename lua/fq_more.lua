-- Added by hand on Fulgora at 59 to 60 h, kept here to build again: rare recyclers off the rare wheel; an uncommon recycler each for surplus processing units and low density structures.
local s=game.surfaces.fulgora local F="player" local D=defines.direction
local function g(n,x,y,d,q) return s.create_entity{name="entity-ghost",inner_name=n,position={x,y},direction=d,force=F,quality=q or "normal"} end
local function ask(k,i,n,q,c) k.get_logistic_sections().sections[1].set_slot(i,{value={type="item",name=n,quality=q,comparator="="},min=c}) end
for _,b in pairs(s.find_entities_filtered{area={{-60,-95},{-42,-86}},type={"simple-entity","cliff","simple-entity-with-owner"}}) do b.order_deconstruction(F) end
local w=ARGS.kv.part
if w=="rare" then local k=s.find_entities_filtered{name="requester-chest",position={-43.5,-82.5}}[1] local i=20 for n,c in pairs{["steel-plate"]=40,["iron-gear-wheel"]=80,concrete=40,["processing-unit"]=12} do ask(k,i,n,"rare",c) i=i+1 end
 local m=g("assembling-machine-2",-42.5,-79.5) m.set_recipe("recycler","rare") g("fast-inserter",-43.5,-81.5,D.north) local h=g("fast-inserter",-40.5,-80.5,D.west)
elseif w=="cable" then local r=g("requester-chest",-49.5,-91.5) ask(r,1,"copper-plate","uncommon",50) g("fast-inserter",-48.5,-91.5,D.west) local m=g("assembling-machine-2",-46.5,-91.5) m.set_recipe("copper-cable","uncommon") g("fast-inserter",-44.5,-91.5,D.west) g("passive-provider-chest",-43.5,-91.5) g("medium-electric-pole",-49.5,-92.5) g("medium-electric-pole",-44.5,-92.5)
elseif w then local x=tonumber(ARGS.kv.x) local r=g("requester-chest",x-.5,-93.5) ask(r,1,ARGS.kv.item,ARGS.kv.q or "normal",tonumber(ARGS.kv.n or 100)) g("fast-inserter",x-.5,-92.5,D.north) g("recycler",x,-90,D.south,"uncommon") g("passive-provider-chest",x+.5,-87.5) if ARGS.kv.pole then g("medium-electric-pole",x+1.5,-92.5) end end
rcon.print("asked")
