local STG={{{4,0},{0,4},{-5,0},{-1,4},{0,-5},{4,-1},{4,1},{1,4},{-1,-5},{-2,4},{4,2},{2,4},{4,-2},{-5,-1},{-5,1},{1,-5},{3,4},{4,-3},{4,3},{-2,-5},{-5,2},{2,-5},{-5,-2},{-3,4},{3,-5},{-5,-3},{-5,3},{-4,4},{4,-4},{-3,-5},{4,4},{-4,-5},{-5,-4},{4,-5},{-5,4},{-5,-5},{0,5},{-6,0},{1,5},{0,-6},{0,6},{-6,1},{0,-7},{1,6},{-1,-6},{-7,0},{5,3},{-8,0},{-7,1},{-6,2},{-1,-7},{5,4},{-8,1},{-7,2},{-6,3},{6,3},{-6,4},{6,4},{-8,2},{-7,3},{-5,6},{-7,4},{-6,6},{-5,7},{-6,7},{-5,8},{-7,6},{-7,7},{-6,8},{-7,8}},{{5,-1},{5,-2},{2,5},{6,-1},{-6,-2},{7,-1},{5,-3},{6,-2},{-2,-6},{3,5},{2,6},{-3,-6},{7,-2},{-6,-3},{4,5},{3,6},{-7,-2},{2,7},{5,-4},{6,-3},{-2,-7},{3,7},{4,6},{-8,-2},{6,-4},{-3,-7},{7,-3},{-4,-6},{-6,-4},{-7,-3},{-7,-4},{-8,-3},{4,7},{-4,-7},{7,-4},{-8,-4}},{{5,1},{1,-6},{6,1},{5,2},{-2,5},{6,2},{7,1},{-3,5},{1,-7},{-2,6},{2,-6},{2,-7},{-3,6},{-2,7},{3,-6},{7,2},{-4,5},{-4,6},{3,-7},{-3,7},{-4,7},{5,6},{5,7},{6,6},{6,7},{7,6},{5,8},{7,7},{6,8},{7,8}},{{0,8},{-1,8},{1,8},{0,9},{1,9},{2,8},{0,10},{-1,9},{-1,10},{-2,9},{3,8},{2,9},{1,10},{-3,9},{3,9},{4,8},{2,10},{4,9},{3,10},{-4,9},{-3,10},{-5,9},{-4,10},{5,9},{-3,11},{4,10},{-4,11},{-5,10},{6,9},{-5,11},{7,9},{6,10},{8,9},{6,11},{7,10},{8,10},{7,11},{8,11}}}
-- (written by make.py: the cells above are the platform's stages)  The platform's supply, called every half minute: floor ordered where it is missing, stage by stage;
-- what the platform still needs is counted (its ghosts, its floor, its stock), robots lay it into the ready rocket, and the full rocket flies.
local KEEP={{["iron-plate"]=250},{["iron-plate"]=300},{["iron-plate"]=300,["space-platform-foundation"]=6},{["space-platform-foundation"]=15}}
local SPARE={{"iron-plate",900},{"space-platform-foundation",20},{"asteroid-collector",1},{"crusher",1},{"inserter",2},{"fast-inserter",1},{"medium-electric-pole",2},{"gun-turret",1},{"assembling-machine-2",1},{"solar-panel",1},{"electric-furnace",1}}
local g=game.surfaces.gleba local F=game.forces.player local e=g.find_entities_filtered{name="rocket-silo"}[1] local p for _,q in pairs(F.platforms) do p=q end
local I=defines.inventory.rocket_silo_attached_cargo_unit
local out={} local function say(x) out[#out+1]=x end local function done() rcon.print(table.concat(out," ")) end
local hub=p and p.hub local net=e.logistic_network or g.find_logistic_network_by_position(e.position,"player")
local wt=function(n) return prototypes.item[n].weight/1000 end
local load,w,lack={},0,{}
local function want(n,c) if c<=0 then return end local have=net.get_item_count(n)-(load[n] or 0) local fit=math.floor((1000-w)/wt(n)+1e-6) local k=math.min(c,have,fit) if have<c then lack[#lack+1]=n..":"..(c-math.max(have,0)) end if k>0 then load[n]=(load[n] or 0)+k w=w+k*wt(n) end end
if hub then local s=p.surface local left={} for _,i in pairs(hub.get_inventory(defines.inventory.hub_main).get_contents()) do left[i.name]=(left[i.name] or 0)+i.count end
 local open=true
 for k,C in ipairs(STG) do local need={} local n=0 local seen={}
  for _,c in pairs(C) do local q={c[1]+0.5,c[2]+0.5} if s.get_tile(c[1],c[2]).name~="space-platform-foundation" then n=n+1 if open and s.count_entities_filtered{name="tile-ghost",position=q}==0 then s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position=q,force=F} end end
   for _,h in pairs(s.find_entities_filtered{name="entity-ghost",position=q}) do if not seen[h.unit_number or h.position.x..","..h.position.y] then seen[h.unit_number or h.position.x..","..h.position.y]=1 local it=h.ghost_prototype.items_to_place_this[1].name need[it]=(need[it] or 0)+1 end end end
  need["space-platform-foundation"]=(need["space-platform-foundation"] or 0)+n for i,c in pairs(KEEP[k] or {}) do need[i]=(need[i] or 0)+c end
  local short,blk="",false local order={} for i in pairs(need) do order[#order+1]=i end table.sort(order,function(a,b) local fa,fb=a=="iron-plate" and 2 or a=="space-platform-foundation" and 1 or 0, b=="iron-plate" and 2 or b=="space-platform-foundation" and 1 or 0 if fa~=fb then return fa<fb end return a<b end)
  for _,i in ipairs(order) do local c=need[i] local u=math.min(c,left[i] or 0) left[i]=(left[i] or 0)-u if c>u then short=short.." "..i:sub(1,12)..":"..(c-u) if i~="iron-plate" then blk=true end want(i,c-u) end end
  if short~="" then say("stage"..k.." lacks"..short) if blk then open=false end end end
 for _,q in ipairs(SPARE) do want(q[1],q[2]-(left[q[1]] or 0)) end
else want("space-platform-starter-pack",1) local miss="" for i,c in pairs{["space-platform-foundation"]=150,["asteroid-collector"]=2,crusher=3,["gun-turret"]=4,["solar-panel"]=7,["assembling-machine-2"]=2,["electric-furnace"]=1,["medium-electric-pole"]=9,inserter=17,["fast-inserter"]=1,["processing-unit"]=100,["low-density-structure"]=100,["rocket-fuel"]=100} do local h=net.get_item_count(i) if h<c then miss=miss.." "..i..":"..(c-h) end end if miss~="" and not p then say("not yet: ground lacks"..miss.." parts "..e.rocket_parts) return done() end end
if e.rocket_silo_status~=defines.rocket_silo_status.rocket_ready then say("| rocket not ready, parts "..e.rocket_parts) return done() end
for _,q in pairs(g.find_entities_filtered{name="item-request-proxy",position=e.position,radius=5}) do if q.proxy_target==e then say("| loading") return done() end end
local v=e.get_inventory(I) local r,vw="",0 for _,c in pairs(v.get_contents()) do vw=vw+wt(c.name)*c.count r=r.." "..c.name.."="..c.count end
if vw>0 then
 if not p then local q=F.create_space_platform{name="lantern",planet="gleba",starter_pack="space-platform-starter-pack"} local ok=e.launch_rocket() if ok then q.apply_starter_pack() else q.destroy(1) end say("| starter pack launched "..tostring(ok)) return done() end
 if not hub then say("| the hub is on its way") return done() end
 say("| launched "..tostring(e.launch_rocket{type=defines.cargo_destination.station,station=hub}).." "..vw.."kg"..r) return done() end
for _,s in pairs{g,hub and p.surface} do local n=0 for _,q in pairs(s.find_entities_filtered{type="cargo-pod"}) do if s~=g or (q.position.x-e.position.x)^2+(q.position.y-e.position.y)^2>64 then n=n+1 end end if n>0 then say("| "..n.." pod under way") return done() end end
if p and not hub then say("| the hub is on its way") return done() end
if w<(hub and 600 or 1) then say("| too little to fly: "..w.."kg; ground lacks "..table.concat(lack," ")) return done() end
local slot,plan,n=0,{},0 for k,c in pairs(load) do local z=prototypes.item[k].stack_size local L={} while c>0 and slot<#v do local a=math.min(z,c) L[#L+1]={inventory=I,stack=slot,count=a} c=c-a slot=slot+1 end if #L>0 then plan[#plan+1]={id={name=k},items={in_inventory=L}} n=n+1 end end
g.create_entity{name="item-request-proxy",position=e.position,force=e.force,target=e,modules=plan} local q="" for k,c in pairs(load) do q=q.." "..k.."="..c end say("| ordered "..w.."kg"..q..(#lack>0 and " ground lacks "..table.concat(lack," ") or "")) done()
