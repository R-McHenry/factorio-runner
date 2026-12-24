-- few construction robots left (raids kill them): nothing else is fetched until the spare ones are in the ports
local all=0 for _,l in pairs(game.forces.player.logistic_networks) do for _,n in pairs(l) do all=all+n.all_construction_robots end end
if all<40 then
local s=game.surfaces.nauvis local f=game.forces.player local g,p=0,0
for _,e in pairs(s.find_entities_filtered{type="entity-ghost"}) do if e.position.x<-300 or e.ghost_name:find("turret") then e.destroy() g=g+1 end end
for _,e in pairs(s.find_entities_filtered{type="item-request-proxy",force=f}) do e.destroy() p=p+1 end
local have=0 for _,n in pairs(f.logistic_networks.nauvis or {}) do have=have+n.get_item_count("construction-robot") end
local P=s.find_entities_filtered{name="roboport",force=f} table.sort(P,function(a,b) return (a.position.x-132)^2+(a.position.y+4)^2<(b.position.x-132)^2+(b.position.y+4)^2 end)
local asked=0 for i=1,3 do local v=P[i].get_inventory(defines.inventory.roboport_robot) local spots={} for k=1,#v do local st=v[k] local room=(not st.valid_for_read) and 50 or (st.name=="construction-robot" and 50-st.count or 0) local c=math.min(room,have,20) if c>0 then spots[#spots+1]={inventory=defines.inventory.roboport_robot,stack=k-1,count=c} have=have-c asked=asked+c break end end
 if #spots>0 then s.create_entity{name="item-request-proxy",position=P[i].position,force=f,target=P[i],modules={{id={name="construction-robot",quality="normal"},items={in_inventory=spots}}}} end end
rcon.print("ghosts off "..g..", orders off "..p..", robots asked "..asked)
return end
-- supply.lua: robots are asked (item requests, as `fk carry` makes them) to bring rounds to guns that run low and packs no belt brings to the labs.
-- one rule in place of a hundred `on ... carry` rules, which slowed the game to a tenth
local s=game.surfaces.nauvis local f=game.forces.player local stock={}
for _,l in pairs(f.logistic_networks) do for _,n in pairs(l) do for _,i in pairs{"firearm-magazine","piercing-rounds-magazine","military-science-pack","space-science-pack","repair-pack","productivity-module","flying-robot-frame","processing-unit","rail"} do stock[i]=(stock[i] or 0)+n.get_item_count(i) end end end
local asked={} for _,p in pairs(s.find_entities_filtered{type="item-request-proxy",force=f}) do if p.proxy_target then asked[p.proxy_target.unit_number]=true end end
local out={}
local function ask(e,id,item,n) local v=e.get_inventory(id) local spots,left={},n
 for i=1,#v do local st=v[i] local k=0 if not st.valid_for_read then if st.can_set_stack{name=item,count=1} then k=200 end elseif st.name==item then k=math.max(0,prototypes.item[item].stack_size-st.count) end
  if k>0 and left>0 then local c=math.min(k,left) spots[#spots+1]={inventory=id,stack=i-1,count=c} left=left-c end end
 if #spots>0 then s.create_entity{name="item-request-proxy",position=e.position,force=f,target=e,modules={{id={name=item,quality="normal"},items={in_inventory=spots}}}} out[item]=(out[item] or 0)+1 stock[item]=stock[item]-n return true end end
for _,g in pairs(s.find_entities_filtered{name="gun-turret",force=f}) do local v=g.get_inventory(defines.inventory.turret_ammo) if not asked[g.unit_number] and v.get_item_count()<15 and stock["firearm-magazine"]>=10 then ask(g,defines.inventory.turret_ammo,"firearm-magazine",10) end end
local L=s.find_entities_filtered{name="lab",force=f}
for _,k in pairs{{"military-science-pack",8},{"space-science-pack",20}} do local low={} for _,l in pairs(L) do if not asked[l.unit_number] and l.get_inventory(defines.inventory.lab_input).get_item_count(k[1])<k[2]/2 then low[#low+1]=l end end
 local n=math.min(k[2],math.floor((stock[k[1]] or 0)/math.max(1,#low))) if #low>0 and n>=2 then for _,l in pairs(low) do if ask(l,defines.inventory.lab_input,k[1],n) then asked[l.unit_number]=true end end end end
-- what the pack makers wait for is brought from the stock: module, frame and unit
for _,e in pairs(s.find_entities_filtered{type="assembling-machine",force=f}) do local r=e.get_recipe() local L=r and ({["production-science-pack"]={{"productivity-module",4,8,0},{"rail",40,90,0}},["utility-science-pack"]={{"processing-unit",5,20,200},{"flying-robot-frame",3,6,4}}})[r.name]
 for _,w in pairs(L or {}) do if not asked[e.unit_number] and e.get_item_count(w[1])<w[2] and stock[w[1]]>=w[3]+w[4] then if ask(e,defines.inventory.crafter_input,w[1],w[3]) then asked[e.unit_number]=true end end end end
-- finished logistic robots go into a roboport in the middle; construction robots too while the ports hold under 300
local P=s.find_entities_filtered{name="roboport",force=f,position={166,60},radius=90} local cons=0 for _,l in pairs(f.logistic_networks) do for _,n in pairs(l) do cons=cons+n.all_construction_robots end end
for _,k in pairs{{"logistic-robot",5,0},{"construction-robot",20,20}} do local have=0 for _,l in pairs(f.logistic_networks) do for _,n in pairs(l) do have=have+n.get_item_count(k[1]) end end
 have=have-k[3] if k[1]=="construction-robot" and cons>=300 then have=0 end
 if have>=k[2] then for _,p in pairs(P) do if not asked[p.unit_number] and p.get_inventory(defines.inventory.roboport_robot).count_empty_stacks()>2 then stock[k[1]]=have if ask(p,defines.inventory.roboport_robot,k[1],math.min(have,40)) then asked[p.unit_number]=true break end end end end end
rcon.print("supply "..serpent.line(out))
