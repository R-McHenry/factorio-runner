-- The two far mines have networks of their own, fed over depot belts. What their ghosts lack, and a stock of rounds, turrets, poles and builders, is asked for
-- in the depot chest at home (a player's request on a chest: home's robots bring it), as far as home has it. ARGS [robots=14] [mags=600] [turrets=8]
local s,F,K=game.surfaces.nauvis,game.forces.player,ARGS.kv local out={}
local home=s.find_logistic_network_by_position({18,48},F) if not home then rcon.print("home has no power") return end
for _,d in pairs{{"east",{136.5,-62.5},{202,-66}},{"west",{-104.5,139.5},{-109,166}}} do
 local c=s.find_entities_filtered{name="steel-chest",position=d[2],radius=.6}[1] local far=s.find_logistic_network_by_position(d[3],F)
 if not far then for _,p in pairs(s.find_entities_filtered{name="roboport",position=d[3],radius=3}) do out[#out+1]=d[1].." port dead" end end
 if c and far and far~=home and not c.item_request_proxy and c.get_inventory(1).is_empty() then local w={}
  for _,g in pairs(s.find_entities_filtered{name="entity-ghost",force=F}) do local x=g.position.x if (d[1]=="east" and x>200) or (d[1]=="west" and x<-125) then local it=g.ghost_prototype.items_to_place_this[1] w[it.name]=(w[it.name] or 0)+it.count end end
  for n,k in pairs{["firearm-magazine"]=tonumber(K.mags or 600),["gun-turret"]=tonumber(K.turrets or 8),["medium-electric-pole"]=12,["big-electric-pole"]=3,["transport-belt"]=20,["inserter"]=6,["electric-mining-drill"]=2,["electric-furnace"]=2,["repair-pack"]=40} do w[n]=(w[n] or 0)+k end
  local ins,st,o={},0,{} local function ask(n,k) local z=prototypes.item[n].stack_size k=math.min(k,z) if k>0 and st<40 then ins[#ins+1]={id={name=n},items={in_inventory={{inventory=defines.inventory.chest,stack=st,count=k}}}} st=st+1 o[#o+1]=n.."="..k end end
  local r=math.min(tonumber(K.robots or 14)-far.all_construction_robots,home.get_item_count("construction-robot"),8) if r>0 and home.get_item_count("construction-robot")>=(far.all_construction_robots==0 and 12 or 30) then ask("construction-robot",r) end
  for n,k in pairs(w) do ask(n,math.min(k-far.get_item_count(n),home.get_item_count(n))) end
  if #ins>0 then s.create_entity{name="item-request-proxy",position=c.position,force=F,target=c,modules=ins} end out[#out+1]=d[1].." "..table.concat(o," ") end end
-- the east's first port or a big pole of the way is down: the middle port (154,-66) stands till home's builders have mended it, then goes again (home's robots would fly over nests)
do local mid,ok=nil,true for _,e in pairs(s.find_entities_filtered{position={154,-66},radius=1.5,force=F}) do if e.name=="roboport" or (e.name=="entity-ghost" and e.ghost_name=="roboport") then mid=e end end
 local p=s.find_entities_filtered{name="roboport",position={202,-66},radius=1.5}[1] if not p or p.energy<1e6 then ok=false end
 for _,g in pairs(s.find_entities_filtered{name="entity-ghost",area={{162,-75},{209,-55}}}) do ok=false end
 if not ok and not mid then s.create_entity{name="entity-ghost",inner_name="roboport",position={154,-66},force=F} out[#out+1]="middle port asked for" elseif ok and mid and mid.valid then if mid.name=="roboport" then mid.order_deconstruction(F) else mid.destroy() end out[#out+1]="middle port down" end end
rcon.print(#out>0 and table.concat(out,"; ") or "nothing to send")
