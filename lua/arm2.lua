-- An arm of the east street makes something else: its recipe's goods (three rounds of them) added to the chest that feeds it, the output hand's limit moved to it. ARGS at=X,Y (machine) item=NAME n=STOCK k=ROUNDS
local k=ARGS.kv local s=game.surfaces.nauvis local x,y=k.at:match("([%d.-]+),([%d.-]+)") local m=s.find_entities_filtered{type="assembling-machine",position={x,y},radius=1}[1]
local r=game.forces.player.recipes[k.item] m.set_recipe(r.name) local inn,out
for _,i in pairs(s.find_entities_filtered{type="inserter",area={{x-4,y-4},{x+4,y+4}}}) do if i.drop_target==m and i.pickup_target and i.pickup_target.name=="requester-chest" then inn=i elseif i.pickup_target==m and i.drop_target and i.drop_target.type=="logistic-container" then out=i end end
if not inn or not out then rcon.print("no hands") return end
local sec=inn.pickup_target.get_logistic_sections().sections[1] local have={} for j=1,sec.filters_count do local f=sec.filters[j] if f and f.value then have[f.value.name]=j end end
local free=sec.filters_count+1 for _,g in pairs(r.ingredients) do if g.type=="item" then local j=have[g.name] or free if not have[g.name] then free=free+1 end local c=g.amount*tonumber(k.k or 2) local o=have[g.name] and sec.filters[j].min or 0 sec.set_slot(j,{value={type="item",name=g.name,quality="normal",comparator="="},min=math.max(c,o)}) end end
out.get_control_behavior().logistic_condition={comparator="<",constant=tonumber(k.n),first_signal={type="item",name=k.item}}
rcon.print(m.name.." makes "..k.item.." chest "..inn.pickup_target.position.x..","..inn.pickup_target.position.y.." hand holds "..(inn.held_stack.valid_for_read and inn.held_stack.name or "-"))
