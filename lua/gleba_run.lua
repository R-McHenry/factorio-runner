-- the spider's round on Gleba, a step every five game seconds (storage.gr = {k=stage, n=steps in it}):
-- 1 camp: guards, wire, iron smelted from the spider's ore, guns and rounds aboard, wait for dusk; 2, 3 yumako; 4, 5 jellynut; 6 home, fruit and spoilage out; 7, 8 the nest at (-155,247); 9, 10 the nest at (85,-127); 11 home with the eggs at dawn; 12 nutrients, 13 breeding, 14 bioflux, 15 science: one biochamber after another
local G=storage.gr or {k=1,n=0} storage.gr=G G.n=G.n+1 if G.hold then return end
local s=game.surfaces.gleba local sp for _,e in pairs(s.find_entities_filtered{name="spidertron"}) do sp=e end if not sp then G.dead=G.dead or game.tick return end
local INV=defines.inventory local tr=sp.get_inventory(INV.spider_trunk) local function has(i) return tr.get_item_count(i) end
local net=s.find_logistic_network_by_position({7,-2},"player") local function stock(i) return net and net.get_item_count(i) or 0 end
local function d2(p,x,y) return (p.x-x)^2+(p.y-y)^2 end local function near(x,y) return not sp.autopilot_destination and d2(sp.position,x,y)<64 end
local function go(x,y) sp.autopilot_destination=nil sp.add_autopilot_destination{x,y} end
local function nxt(k) G.k=k G.n=0 G.z=0 G["t"..k]=game.tick end
local function slots(e,t) local L=e.get_logistic_sections() while L.sections_count>0 do L.remove_section(1) end local c=L.add_section() local i=0 for _,q in ipairs(t) do i=i+1 c.set_slot(i,{value={type="item",name=q[1],quality="normal",comparator="="},min=q[2],max=q[3]}) end end
local function chest(x,y,t) local e=s.find_entities_filtered{type="logistic-container",position={x+.5,y+.5},radius=.4}[1] if e then slots(e,t) end end
local function gather(name,n) local x,y=sp.position.x,sp.position.y local L=s.find_entities_filtered{name=name,position={x,y},radius=19} table.sort(L,function(a,b) return d2(a.position,x,y)<d2(b.position,x,y) end)
 local o,left=0,0 for _,e in ipairs(L) do if e.to_be_deconstructed() then left=left+1 elseif o<n and e.minable and e.order_deconstruction("player") then o=o+1 end end return o,left end
local function proxy(e,item,inv,n) if #s.find_entities_filtered{position=e.position,radius=0.5,name="item-request-proxy"}==0 then s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name=item,quality="normal"},items={in_inventory={{inventory=inv,stack=0,count=n}}}}}} end end
local function arm(x,y,r) local a,all=0,0 for _,e in pairs(s.find_entities_filtered{position={x,y},radius=r,name="gun-turret"}) do all=all+1 if e.get_inventory(INV.turret_ammo).get_item_count()>2 then a=a+1 else proxy(e,"piercing-rounds-magazine",INV.turret_ammo,10) end end return a,all end
-- where to stand for N plants: the nearest place with at least N within the robots' reach
local function best(name,want) local N=s.find_entities_filtered{type="unit-spawner"} local L={} for _,p in pairs(s.find_entities_filtered{name=name}) do local ok=true for _,q in pairs(N) do if d2(p.position,q.position.x,q.position.y)<(q.name=="gleba-spawner" and 4400 or 2500) then ok=false end end if ok then L[#L+1]=p end end local bx,by,bs=0,0,-1e9 for _,p in ipairs(L) do local c=0 for _,q in ipairs(L) do if d2(p.position,q.position.x,q.position.y)<256 then c=c+1 end end local r=math.min(c,want)*60-(p.position.x^2+p.position.y^2)^.5 if r>bs then bs=r bx,by=math.floor(p.position.x),math.floor(p.position.y) end end G["left_"..name]=#L if #L==0 then return 12,9 end return bx,by end
local function ghost(n,x,y) if s.can_place_entity{name=n,position={x,y},force="player"} then s.create_entity{name="entity-ghost",inner_name=n,position={x,y},force="player"} return true end end
local function siege(nx,ny) local C={} for dx=-17,17 do for dy=-17,17 do local a=dx*dx+dy*dy local x,y=nx+dx,ny+dy if a>=72 and a<=290 and d2(sp.position,x,y)<300 and s.can_place_entity{name="gun-turret",position={x,y},force="player"} then C[#C+1]={x,y,d2(sp.position,x,y)} end end end table.sort(C,function(a,b) return a[3]<b[3] end)
 local P={} for _,c in ipairs(C) do local ok=#P<8 for _,p in ipairs(P) do if math.abs(p[1]-c[1])<2 and math.abs(p[2]-c[2])<2 then ok=false end end if ok and ghost("gun-turret",c[1],c[2]) then P[#P+1]=c end end return #P end
local function fight(nx,ny,k,x,y) local a=arm(nx,ny,24) local sw=s.find_entities_filtered{position={nx,ny},radius=9,type="unit-spawner"}[1] G["nest"..k]=(sw and math.floor(sw.health) or 0).." guns "..a
 if sw and G.n<200 then return end local l=0 for _,e in pairs(s.find_entities_filtered{position={nx,ny},radius=20,name="item-on-ground"}) do l=l+1 e.order_deconstruction("player") end G.z=G.z+1
 if G.z>2 then for _,e in pairs(s.find_entities_filtered{position={nx,ny},radius=24,name="gun-turret"}) do e.order_deconstruction("player") end for _,e in pairs(s.find_entities_filtered{position={nx,ny},radius=24,name="entity-ghost"}) do e.destroy() end end
 if (G.z>6 and l==0 and #s.find_entities_filtered{position={nx,ny},radius=24,name="gun-turret"}==0) or G.z>30 then G["eggs"..k]=has("pentapod-egg") go(x,y) nxt(k+1) end end
local function cell(x,r,d) G["c"..x]=s.create_entity{name="entity-ghost",inner_name="biochamber",position={x+.5,20.5},recipe=r,direction=d,force="player"}~=nil end
local function chamber(x) return s.find_entities_filtered{name="biochamber",position={x+.5,20.5},radius=1}[1] end
local function wire(x,y,u,v) local id=defines.wire_connector_id.pole_copper local function pole(x,y) return s.find_entities_filtered{type="electric-pole",position={x,y},radius=1}[1] end local a,b=pole(x,y),pole(u,v) return a and b and a.get_wire_connector(id,true).connect_to(b.get_wire_connector(id,true)) end
if G.k>1 and G.k<11 and sp.health<1300 and not G.flee then G.flee=(G.fled or 0)+1 G.fled=G.flee go(12,9) nxt(G.only and 6 or 21) end if G.k>20 then G.flee=nil end
if G.k==1 then
 if (storage.leg or 0)<34 then return end
 if not G.set then G.set=true slots(sp,{{"gun-turret",16,16},{"piercing-rounds-magazine",140,140},{"stone",0,0},{"iron-ore",0,0},{"copper-ore",0,0},{"wood",0,0},{"electronic-circuit",0,0},{"iron-plate",0,0}})
  for _,p in ipairs{{35,23},{24,25},{16,25},{8,25},{33,15}} do ghost("gun-turret",p[1],p[2]) end ghost("electric-furnace",13,4)
  local id=defines.wire_connector_id.pole_copper local function pole(x,y) return s.find_entities_filtered{type="electric-pole",position={x,y},radius=1}[1] end local a,b=pole(18,12),pole(32,19) if a and b then G.wire=a.get_wire_connector(id,true).connect_to(b.get_wire_connector(id,true)) end end
 G.guards=arm(22,18,18) local f=s.find_entities_filtered{name="electric-furnace",position={13.5,4.5},radius=1.5}[1]
 if f then local out=f.get_inventory(INV.crafter_output).get_item_count() G.plates=out if out>=80 then f.order_deconstruction("player") G.smelted=true elseif not G.smelted and f.get_inventory(INV.crafter_input).is_empty() and not f.is_crafting() and stock("iron-ore")>=30 then if #s.find_entities_filtered{position=f.position,radius=0.5,name="item-request-proxy"}==0 then local M={{id={name="iron-ore",quality="normal"},items={in_inventory={{inventory=INV.crafter_input,stack=0,count=50}}}}} if f.get_fuel_inventory() and f.get_fuel_inventory().get_item_count()<5 then M[2]={id={name="wood",quality="normal"},items={in_inventory={{inventory=INV.fuel,stack=0,count=20}}}} end s.create_entity{name="item-request-proxy",position=f.position,force="player",target=f,modules=M} end end end
 G.iron=stock("iron-plate") local day=s.daytime if (G.smelted and day>0.28 and day<0.36) and G.guards>=3 and has("gun-turret")>=16 and has("piercing-rounds-magazine")>=120 then if storage.farm then slots(sp,{{"yumako-seed",48,48},{"passive-provider-chest",1,2}}) nxt(25) else slots(sp,{}) G.ax,G.ay=best("yumako-tree",9) go(G.ax,G.ay) nxt(2) end end
elseif G.k==2 then if near(G.ax or -22,G.ay or 219) or G.n>90 then G.trees=gather("yumako-tree",9) nxt(3) end
elseif G.k==3 and storage.farm then local f=storage.farm local C={} for i=0,1 do C[i]=s.find_entities_filtered{type="logistic-container",position={f.x+.5-i,f.y-2.5},radius=.4}[1] end
 if G.n==1 and C[0] then G.crop=C[0].get_item_count("yumako") C[0].order_deconstruction("player") end if C[1] and C[1].get_item_count("yumako-seed")<20 and has("yumako-seed")>0 then proxy(C[1],"yumako-seed",INV.chest,math.min(48,has("yumako-seed"))) end
 if not C[0] and #s.find_entities_filtered{name="entity-ghost",position={f.x+.5,f.y-2.5},radius=.4}==0 then s.create_entity{name="entity-ghost",inner_name="passive-provider-chest",position={f.x+.5,f.y-2.5},force="player"} end
 if (C[0] and not C[0].to_be_deconstructed() and G.n>5) then G.z=G.z+1 end if G.z>5 or G.n>50 then if stock("jellynut")>300 then go(12,9) nxt(6) else G.bx,G.by=best("jellystem",6) go(G.bx,G.by) nxt(4) end end
elseif G.k==3 then local _,l=gather("yumako-tree",0) if l==0 then G.z=G.z+1 end if G.z>6 or G.n>50 then G.bx,G.by=best("jellystem",6) go(G.bx,G.by) nxt(4) end
elseif G.k==4 then if near(G.bx or 7,G.by or -190) or G.n>120 then G.stems=gather("jellystem",8) nxt(5) end
elseif G.k==5 then local _,l=gather("jellystem",0) if l==0 then G.z=G.z+1 end if G.z>6 or G.n>50 then go(12,9) nxt(6) end
elseif G.k==6 then if near(12,9) or G.n>60 then if G.z==0 then G.keep=math.max(0,has("yumako")-500) slots(sp,{{"yumako",0,G.keep},{"jellynut",0,0},{"spoilage",0,0},{"yumako-seed",0,0},{"jellynut-seed",0,0},{"iron-ore",0,0},{"stone",0,0}})
   if not chamber(12) and not s.find_entities_filtered{name="biochamber",position={25.5,23.5},radius=1}[1] then for _,g in pairs(s.find_entities_filtered{name="entity-ghost",ghost_name="biochamber"}) do g.destroy() end cell(12,"nutrients-from-yumako-mash") wire(18,12,6,16) end end G.z=G.z+1
  if (has("yumako")<=G.keep and has("jellynut")==0 and G.z>8) or G.z>40 then slots(sp,{{"yumako-seed",0,0},{"jellynut-seed",0,0},{"spoilage",0,0}}) if G.only then nxt(20) else go(-142,240) nxt(7) end end end
elseif G.k==7 then local n=G.nest or {-155,247,-142,240} if near(n[3],n[4]) or G.n>60 then G.g1=siege(n[1],n[2]) nxt(8) end
elseif G.k==8 then local n=G.nest or {-155,247} if G.nest then fight(n[1],n[2],8,12,9) if G.k==9 then nxt(21) end else fight(-155,247,8,72,-117) end if G.k==9 then chest(20,0,{{"spoilage",200},{"nutrients",20},{"landfill",2},{"iron-plate",60},{"electronic-circuit",20}}) end
elseif G.k==9 then if near(72,-117) or G.n>90 then G.g2=siege(85,-127) nxt(10) end
elseif G.k==10 then fight(85,-127,10,12,9)
elseif G.k==11 then if near(12,9) or G.n>60 then G.home=has("pentapod-egg") slots(sp,{{"pentapod-egg",0,0},{"spoilage",0,0}})
  chest(20,0,{{"spoilage",200},{"nutrients",20},{"landfill",2},{"iron-plate",60},{"electronic-circuit",20},{"pentapod-egg",1},{"yumako",20}}) chest(25,20,{{"pentapod-egg",math.max(1,G.home-2)}}) chest(9,20,{{"yumako-mash",40},{"nutrients",5}}) nxt(12) end
elseif G.k==12 then if chamber(12) then cell(28,"pentapod-egg",defines.direction.south) chest(25,20,{{"pentapod-egg",2},{"nutrients",60}}) for _,m in pairs(s.find_entities_filtered{name="assembling-machine-2",position={20.5,3.5},radius=1}) do G.made=m.products_finished end nxt(13) end
elseif G.k==13 then if chamber(28) then cell(4,"bioflux") chest(1,20,{{"yumako-mash",60},{"jelly",48},{"nutrients",10}})
  chest(20,0,{{"spoilage",50},{"nutrients",20},{"landfill",2},{"iron-plate",60},{"electronic-circuit",20},{"yumako",20},{"jellynut",20}}) nxt(14) end
elseif G.k==14 then if not G.more and stock("pentapod-egg")>=4 then G.more=true chest(20,0,{{"spoilage",50},{"nutrients",20},{"landfill",2},{"iron-plate",60},{"electronic-circuit",20},{"pentapod-egg",1},{"yumako",20},{"jellynut",20}}) end if chamber(4) and game.forces.player.recipes["agricultural-science-pack"].enabled then cell(20,"agricultural-science-pack") chest(17,20,{{"pentapod-egg",4},{"bioflux",20},{"nutrients",10}}) nxt(15) end end
if G.k==21 and (near(12,9) or G.n>60) then G.home=has("pentapod-egg") slots(sp,{{"pentapod-egg",0,0},{"spoilage",0,0}}) chest(25,20,{{"pentapod-egg",math.max(1,G.home)},{"nutrients",60}}) nxt(22)
elseif G.k==22 and chamber(4) and chamber(20) then G.eg=nil nxt(24)
elseif G.k==22 and stock("pentapod-egg")>=3 and G.n>12 then chest(25,20,{{"pentapod-egg",1},{"nutrients",60}}) chest(20,0,{{"nutrients",20},{"landfill",2},{"iron-plate",60},{"electronic-circuit",20},{"pentapod-egg",1},{"yumako",20},{"jellynut",20}})
 if game.forces.player.recipes["agricultural-science-pack"].enabled then cell(20,"agricultural-science-pack") chest(17,20,{{"pentapod-egg",3},{"bioflux",20},{"nutrients",10}}) end nxt(23)
elseif G.k==23 and chamber(20) and not chamber(4) and G.n>12 then cell(4,"bioflux") chest(1,20,{{"yumako-mash",60},{"jelly",48},{"nutrients",10}}) nxt(24) end
if G.k==20 and chamber(4) and chamber(20) then nxt(24)
elseif G.k==24 and G.n>40 and (stock("yumako")<10 or stock("jellynut")<10) and stock("bioflux")<(G.goal or 400) then G.only=true G.trips=(G.trips or 0)+1 if stock("yumako")<10 and has("yumako")>50 then go(12,9) nxt(6) elseif stock("yumako")+has("yumako")>600 then G.bx,G.by=best("jellystem",6) go(G.bx,G.by) nxt(4) elseif storage.farm then slots(sp,{{"yumako-seed",48,48},{"passive-provider-chest",1,2}}) nxt(25) else slots(sp,{}) G.ax,G.ay=best("yumako-tree",9) go(G.ax,G.ay) nxt(2) end end
-- once all four cells stand: the hub keeps spoilage for a cold start, breeding has eggs first, science gets three every two minutes (all it can take with G.full)
if chamber(4) and chamber(20) and chamber(28) and G.k>=20 or G.k==6 then
 if G.full and G.lists~="full" or not G.full and not G.lists then G.lists=G.full and "full" or "slow" chest(20,0,{{"yumako",20},{"jellynut",20},{"spoilage",60}}) chest(25,20,{{"pentapod-egg",2},{"nutrients",90}}) chest(1,20,{{"yumako-mash",45},{"jelly",36},{"nutrients",5}}) chest(9,20,{}) chest(22,22,{{"bioflux",10},{"nutrients",5}}) end
 G.c=((G.c or 0)+1)%24 local e=stock("pentapod-egg") local n=(e>=4 and (G.full or G.c<2)) and 3 or 0 if n~=G.eg then G.eg=n chest(17,20,{{"pentapod-egg",n},{"bioflux",10},{"nutrients",5}}) end end
-- what spoils: chests throw out what they do not ask for; a hand left holding spoilage is taken down and built again
do local e=s.find_entities_filtered{type="logistic-container",position={20.5,.5},radius=.4}[1] local p=e and e.get_requester_point() if p and not p.trash_not_requested then p.trash_not_requested=true end end
for _,x in pairs{1,17,25} do local e=s.find_entities_filtered{type="logistic-container",position={x+.5,20.5},radius=.4}[1] local p=e and e.get_requester_point() if p and not p.trash_not_requested then p.trash_not_requested=true end
 local q={x+1.5,20.5} local h=s.find_entities_filtered{type="inserter",position=q,radius=.4}[1]
 if h and h.held_stack.valid_for_read and h.held_stack.name=="spoilage" then G["stuck"..x]=(G["stuck"..x] or 0)+1 if G["stuck"..x]>3 then h.order_deconstruction("player") G["stuck"..x]=0 G.rebuilt=(G.rebuilt or 0)+1 end
 elseif not h and #s.find_entities_filtered{name="entity-ghost",position=q,radius=.4}==0 then s.create_entity{name="entity-ghost",inner_name="inserter",position=q,direction=12,force="player"} end end
if G.k==25 and (has("yumako-seed")>=40 or G.n>30) then G.ax,G.ay=storage.farm.x+1,storage.farm.y-5 go(G.ax,G.ay) nxt(2) end
if G.k>=11 then arm(22,18,18) end
