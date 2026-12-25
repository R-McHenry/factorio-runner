-- An arm of a quality wheel makes something else: recipe at a quality, its goods asked for in the wheel's chest, the goods of the old recipe given back into the landing pad (robots store them), a feed hand that holds
-- the wrong thing emptied the same way, the output hand's limit moved. ARGS on=SURFACE at=X,Y item=NAME q=QUALITY n=LIMIT [k=ROUNDS]
local k=ARGS.kv local s=game.surfaces[k.on] local x,y=k.at:match("([%d.-]+),([%d.-]+)") x,y=tonumber(x),tonumber(y) local m=s.find_entities_filtered{type="assembling-machine",position={x,y},radius=1}[1]
local pad=s.find_entities_filtered{type="cargo-landing-pad"}[1] for _,c in pairs(m.set_recipe(k.item,k.q) or {}) do pad.insert(c) end
local inn,out for _,i in pairs(s.find_entities_filtered{type="inserter",area={{x-4,y-4},{x+4,y+4}}}) do if i.drop_target==m and i.pickup_target and i.pickup_target.name=="requester-chest" then inn=i elseif i.pickup_target==m and i.drop_target and i.drop_target.type=="logistic-container" then out=i end end
if inn and inn.held_stack.valid_for_read then pad.insert(inn.held_stack) inn.held_stack.clear() end
local sec=inn.pickup_target.get_logistic_sections().sections[1] local have,free={},1 for j=1,40 do local f=sec.get_slot(j) if f and f.value then have[f.value.name.."/"..f.value.quality]=j free=j+1 end end
for _,g in pairs(game.forces.player.recipes[k.item].ingredients) do if g.type=="item" and not have[g.name.."/"..k.q] then sec.set_slot(free,{value={type="item",name=g.name,quality=k.q,comparator="="},min=g.amount*tonumber(k.k or 2)}) free=free+1 end end
if out then local b=out.get_or_create_control_behavior() b.connect_to_logistic_network=true b.logistic_condition={comparator="<",constant=tonumber(k.n),first_signal={type="item",name=k.item,quality=k.q}} end
rcon.print(k.item.."/"..k.q.." at "..x..","..y.." out "..tostring(out~=nil))
