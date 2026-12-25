-- the spider's round on Gleba, a step every few seconds (storage.gr = {k=stage, n=calls in it}): turrets and rounds from the camp, ripe fruit, the nest by turrets, home with the eggs
local G=storage.gr or {k=1,n=0} storage.gr=G G.n=G.n+1
local s=game.surfaces.gleba local sp for _,e in pairs(s.find_entities_filtered{name="spidertron"}) do sp=e end if not sp then G.dead=G.dead or game.tick return end
if G.hold then return end
local tr=sp.get_inventory(defines.inventory.spider_trunk) local function has(i) return tr.get_item_count(i) end
local function near(x,y) return (sp.position.x-x)^2+(sp.position.y-y)^2<36 end
local function go(x,y) sp.autopilot_destination=nil sp.add_autopilot_destination{x,y} end
local function nxt(k) G.k=k G.n=0 G.t=game.tick end
local function want(t) local L=sp.get_logistic_sections() while L.sections_count>0 do L.remove_section(1) end local c=L.add_section() local i=0 for n,q in pairs(t) do i=i+1 c.set_slot(i,{value={type="item",name=n,quality="normal",comparator="="},min=q[1],max=q[2]}) end end
local function gather(name,x,y,n) local L=s.find_entities_filtered{name=name,position={x,y},radius=21} local o,left=0,0 table.sort(L,function(a,b) return (a.position.x-x)^2+(a.position.y-y)^2<(b.position.x-x)^2+(b.position.y-y)^2 end)
 for _,e in ipairs(L) do if e.to_be_deconstructed() then left=left+1 elseif o<n and e.minable and e.order_deconstruction("player") then o=o+1 end end return o,left end
if G.k==1 then if G.n==1 then want{["gun-turret"]={10,10},["piercing-rounds-magazine"]={120,120}} end if has("gun-turret")>=10 and has("piercing-rounds-magazine")>=100 then want{} go(-27,196) nxt(2) end
elseif G.k==2 then if near(-27,196) or G.n>60 then G.o=gather("yumako-tree",sp.position.x,sp.position.y,9) nxt(3) end
elseif G.k==3 then local _,l=gather("yumako-tree",sp.position.x,sp.position.y,0) if l==0 or G.n>36 then go(7,-190) nxt(4) end
elseif G.k==4 then if near(7,-190) or G.n>120 then gather("jellystem",sp.position.x,sp.position.y,4) nxt(5) end
elseif G.k==5 then local _,l=gather("jellystem",sp.position.x,sp.position.y,0) if l==0 then G.z=(G.z or 0)+1 end if (G.z or 0)>5 or G.n>40 then go(70,-118) nxt(6) end
elseif G.k==6 then if near(70,-118) or G.n>60 then local c=0 for _,p in ipairs{{72,-127},{70,-125},{72,-125},{71,-123},{73,-123},{73,-121},{74,-119},{70,-127},{72,-119},{70,-129}} do if s.can_place_entity{name="gun-turret",position=p,force="player"} then s.create_entity{name="entity-ghost",inner_name="gun-turret",position=p,force="player"} c=c+1 end end G.ghosts=c nxt(7) end
elseif G.k==7 then local armed=0
 for _,e in pairs(s.find_entities_filtered{position={72,-122},radius=30,name="gun-turret"}) do if e.get_inventory(defines.inventory.turret_ammo).get_item_count()>2 then armed=armed+1 elseif #s.find_entities_filtered{position=e.position,radius=0.5,name="item-request-proxy"}==0 then s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name="piercing-rounds-magazine",quality="normal"},items={in_inventory={{inventory=defines.inventory.turret_ammo,stack=0,count=10}}}}}} end end G.armed=math.max(armed,G.armed or 0)
 local sw=s.find_entities_filtered{position={85,-127},radius=8,type="unit-spawner"}[1] G.nest=sw and math.floor(sw.health) or 0 if not sw then go(75,-120) nxt(8) elseif G.n>240 then go(10,8) G.gave=true nxt(10) end
elseif G.k==8 then local l=0 for _,e in pairs(s.find_entities_filtered{position={82,-124},radius=24,name="item-on-ground"}) do l=l+1 G.loot=e.stack.name e.order_deconstruction("player") end G.eggs=has("pentapod-egg")
 for _,e in pairs(s.find_entities_filtered{position={82,-124},radius=20,name="slipstack"}) do e.order_deconstruction("player") end
 if G.n>3 then for _,e in pairs(s.find_entities_filtered{position={72,-122},radius=12,name="gun-turret"}) do e.order_deconstruction("player") end end
 if (G.n>5 and l==0 and has("gun-turret")>=8) or G.n>36 then go(10,8) nxt(9) end
elseif G.k==9 then if near(10,8) or G.n>60 then want{["pentapod-egg"]={0,0},["yumako"]={0,0},["jellynut"]={0,0},["spoilage"]={0,0},["yumako-seed"]={0,0},["jellynut-seed"]={0,0},["gun-turret"]={0,0},["piercing-rounds-magazine"]={0,0}} nxt(10) end end
