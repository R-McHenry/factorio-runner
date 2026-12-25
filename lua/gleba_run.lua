-- the spider's round on Gleba, a step every five game seconds (storage.gr = {k=stage, n=steps in it}):
-- 1 camp: guards, wire, iron smelted from the spider's ore, guns and rounds aboard; 2, 3 yumako; 4, 5 the nest at (-155,247); 6, 7 jellynut; 8, 9 the nest at (85,-127); 10 home: eggs and spoilage out, chests' lists; 11 the second biochamber
local G=storage.gr or {k=1,n=0} storage.gr=G G.n=G.n+1 if G.hold then return end
local s=game.surfaces.gleba local sp for _,e in pairs(s.find_entities_filtered{name="spidertron"}) do sp=e end if not sp then G.dead=G.dead or game.tick return end
local INV=defines.inventory local tr=sp.get_inventory(INV.spider_trunk) local function has(i) return tr.get_item_count(i) end
local net=s.find_logistic_network_by_position({7,-2},"player") local function stock(i) return net and net.get_item_count(i) or 0 end
local function d2(p,x,y) return (p.x-x)^2+(p.y-y)^2 end local function near(x,y) return d2(sp.position,x,y)<36 end
local function go(x,y) sp.autopilot_destination=nil sp.add_autopilot_destination{x,y} end
local function nxt(k) G.k=k G.n=0 G.z=0 G["t"..k]=game.tick end
local function slots(e,t) local L=e.get_logistic_sections() while L.sections_count>0 do L.remove_section(1) end local c=L.add_section() local i=0 for _,q in ipairs(t) do i=i+1 c.set_slot(i,{value={type="item",name=q[1],quality="normal",comparator="="},min=q[2],max=q[3]}) end end
local function chest(x,y,t) local e=s.find_entities_filtered{type="logistic-container",position={x+.5,y+.5},radius=.4}[1] if e then slots(e,t) end end
local function gather(name,n) local x,y=sp.position.x,sp.position.y local L=s.find_entities_filtered{name=name,position={x,y},radius=19} table.sort(L,function(a,b) return d2(a.position,x,y)<d2(b.position,x,y) end)
 local o,left=0,0 for _,e in ipairs(L) do if e.to_be_deconstructed() then left=left+1 elseif o<n and e.minable and e.order_deconstruction("player") then o=o+1 end end return o,left end
local function proxy(e,item,inv,n) if #s.find_entities_filtered{position=e.position,radius=0.5,name="item-request-proxy"}==0 then s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name=item,quality="normal"},items={in_inventory={{inventory=inv,stack=0,count=n}}}}}} end end
local function arm(x,y,r) local a,all=0,0 for _,e in pairs(s.find_entities_filtered{position={x,y},radius=r,name="gun-turret"}) do all=all+1 if e.get_inventory(INV.turret_ammo).get_item_count()>2 then a=a+1 else proxy(e,"piercing-rounds-magazine",INV.turret_ammo,10) end end return a,all end
local function ghost(n,x,y) if s.can_place_entity{name=n,position={x,y},force="player"} then s.create_entity{name="entity-ghost",inner_name=n,position={x,y},force="player"} return true end end
local function siege(nx,ny) local C={} for dx=-14,14 do for dy=-14,14 do local a=dx*dx+dy*dy local x,y=nx+dx,ny+dy if a>=72 and a<=200 and d2(sp.position,x,y)<300 and s.can_place_entity{name="gun-turret",position={x,y},force="player"} then C[#C+1]={x,y,d2(sp.position,x,y)} end end end table.sort(C,function(a,b) return a[3]<b[3] end)
 local P={} for _,c in ipairs(C) do local ok=#P<8 for _,p in ipairs(P) do if math.abs(p[1]-c[1])<2 and math.abs(p[2]-c[2])<2 then ok=false end end if ok and ghost("gun-turret",c[1],c[2]) then P[#P+1]=c end end return #P end
local function fight(nx,ny,k,x,y) local a=arm(nx,ny,24) local sw=s.find_entities_filtered{position={nx,ny},radius=9,type="unit-spawner"}[1] G["nest"..k]=(sw and math.floor(sw.health) or 0).." guns "..a
 if sw and G.n<200 then return end local l=0 for _,e in pairs(s.find_entities_filtered{position={nx,ny},radius=20,name="item-on-ground"}) do l=l+1 e.order_deconstruction("player") end G.z=G.z+1
 if G.z>2 then for _,e in pairs(s.find_entities_filtered{position={nx,ny},radius=24,name="gun-turret"}) do e.order_deconstruction("player") end for _,e in pairs(s.find_entities_filtered{position={nx,ny},radius=24,name="entity-ghost"}) do e.destroy() end end
 if (G.z>6 and l==0 and #s.find_entities_filtered{position={nx,ny},radius=24,name="gun-turret"}==0) or G.z>30 then G["eggs"..k]=has("pentapod-egg") go(x,y) nxt(k+1) end end
if G.k==1 then
 if (storage.leg or 0)<34 then return end
 if not G.set then G.set=true slots(sp,{{"gun-turret",16,16},{"piercing-rounds-magazine",140,140},{"stone",0,0},{"iron-ore",0,0},{"copper-ore",0,0},{"wood",0,0},{"electronic-circuit",0,0},{"iron-plate",0,0}})
  for _,p in ipairs{{35,23},{24,25},{16,25},{8,25},{33,15}} do ghost("gun-turret",p[1],p[2]) end ghost("electric-furnace",13,4)
  local id=defines.wire_connector_id.pole_copper local function pole(x,y) return s.find_entities_filtered{type="electric-pole",position={x,y},radius=1}[1] end local a,b=pole(18,12),pole(32,19) if a and b then G.wire=a.get_wire_connector(id,true).connect_to(b.get_wire_connector(id,true)) end end
 G.guards=arm(22,18,18) local f=s.find_entities_filtered{name="electric-furnace",position={13.5,4.5},radius=1.5}[1]
 if f then local out=f.get_inventory(INV.crafter_output).get_item_count() G.plates=out if out>=80 then f.order_deconstruction("player") G.smelted=true elseif not G.smelted and f.get_inventory(INV.crafter_input).is_empty() and not f.is_crafting() and stock("iron-ore")>=30 then if #s.find_entities_filtered{position=f.position,radius=0.5,name="item-request-proxy"}==0 then local M={{id={name="iron-ore",quality="normal"},items={in_inventory={{inventory=INV.crafter_input,stack=0,count=50}}}}} if f.get_fuel_inventory() and f.get_fuel_inventory().get_item_count()<5 then M[2]={id={name="wood",quality="normal"},items={in_inventory={{inventory=INV.fuel,stack=0,count=20}}}} end s.create_entity{name="item-request-proxy",position=f.position,force="player",target=f,modules=M} end end end
 G.iron=stock("iron-plate") if G.smelted and G.iron>=20 and G.guards>=3 and has("gun-turret")>=16 and has("piercing-rounds-magazine")>=120 then slots(sp,{}) go(-27,196) nxt(2) end
elseif G.k==2 then if near(-27,196) or G.n>60 then G.trees=gather("yumako-tree",9) nxt(3) end
elseif G.k==3 then local _,l=gather("yumako-tree",0) if l==0 then G.z=G.z+1 end if G.z>6 or G.n>50 then go(-142,240) nxt(4) end
elseif G.k==4 then if near(-142,240) or G.n>60 then G.g1=siege(-155,247) nxt(5) end
elseif G.k==5 then fight(-155,247,5,7,-190)
elseif G.k==6 then if near(7,-190) or G.n>120 then G.stems=gather("jellystem",5) nxt(7) end
elseif G.k==7 then local _,l=gather("jellystem",0) if l==0 then G.z=G.z+1 end if G.z>6 or G.n>50 then go(72,-117) nxt(8) end
elseif G.k==8 then if near(72,-117) or G.n>60 then G.g2=siege(85,-127) nxt(9) end
elseif G.k==9 then fight(85,-127,9,12,9)
elseif G.k==10 then if near(12,9) or G.n>60 then local eggs=has("pentapod-egg") G.home=eggs slots(sp,{{"pentapod-egg",0,0},{"yumako",0,0},{"jellynut",0,0},{"spoilage",0,0},{"yumako-seed",0,0},{"jellynut-seed",0,0}})
  chest(20,0,{{"spoilage",200},{"nutrients",10},{"landfill",2},{"iron-plate",60},{"electronic-circuit",20},{"pentapod-egg",1}}) if eggs>1 then chest(25,20,{{"pentapod-egg",1},{"nutrients",40}}) end nxt(11) end
elseif G.k==11 then local b=s.find_entities_filtered{name="biochamber"}[1] if b then chest(9,20,{{"yumako-mash",40},{"nutrients",5}}) s.create_entity{name="entity-ghost",inner_name="biochamber",position={12.5,20.5},recipe="nutrients-from-yumako-mash",force="player"} nxt(12) end end
if G.k==11 or G.k==12 then arm(22,18,18) end
