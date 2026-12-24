-- The spidertron hunts nests: said every few seconds, each time it takes the next step a player would. It walks to within about 27 cells of the nearest nest or
-- worm of the round, has its own robots set turrets with rounds in them some 15 cells from it (ghosts, as pasted by a player), waits till nothing of the nest
-- is left in their reach, has them taken up again, goes on; it comes home to restock or when hurt. Nothing is made or moved by script.
-- ARGS on=SURFACE unit=LABEL home=x,y at=x,y r=N [n=14] [mags=10] [done=LABEL] [keep=N: turrets asked for] [min=8]
local k=ARGS.kv local s=game.surfaces[k.on or "nauvis"] local function P(t) local x,y=t:match("(-?[%d.]+),(-?[%d.]+)") return {x=tonumber(x),y=tonumber(y)} end
local function D(a,b) return math.sqrt((a.x-b.x)^2+(a.y-b.y)^2) end local u for _,e in pairs(s.find_entities_filtered{name="spidertron"}) do if e.entity_label==k.unit then u=e end end
if not u then rcon.print("no "..k.unit) return end local n,mags=tonumber(k.n or 14),tonumber(k.mags or 10) local home,at=P(k.home),P(k.at) local tr=u.get_inventory(defines.inventory.spider_trunk)
local T,M=tr.get_item_count("gun-turret"),tr.get_item_count("firearm-magazine")
local forts={} for _,c in pairs(s.find_entities_filtered{name="iron-chest",force="player",position=u.position,radius=45}) do forts[#forts+1]=c.position end
local function mine(e) for _,c in pairs(forts) do if math.abs(e.position.x-c.x)<5 and math.abs(e.position.y-c.y)<5 then return false end end return D(e.position,home)>tonumber(k.free or 0) end
local set,gh={},{} for _,e in pairs(s.find_entities_filtered{name="gun-turret",force="player",position=u.position,radius=24}) do if mine(e) then set[#set+1]=e end end
for _,e in pairs(s.find_entities_filtered{ghost_name="gun-turret",force="player",position=u.position,radius=24}) do if mine(e) then gh[#gh+1]=e end end
local function near(p,r) return s.find_entities_filtered{type={"unit-spawner","turret"},force="enemy",position=p,radius=r} end
local moving=u.autopilot_destination~=nil local hp=u.get_health_ratio()
if hp<0.65 and D(u.position,home)>8 then for _,e in pairs(set) do if #near(e.position,17.5)==0 and not e.to_be_deconstructed() then e.order_deconstruction("player") end end u.autopilot_destination=home rcon.print("flees, hp "..hp) return end
if #set+#gh>0 then local live=0 for _,e in pairs(set) do if #near(e.position,17.5)>0 then live=live+1 end end
 local foes=s.count_entities_filtered{type="unit",force="enemy",position=u.position,radius=32}
 if live>0 or foes>0 then for _,e in pairs(set) do if e.to_be_deconstructed() then e.cancel_deconstruction("player") end local c=e.get_inventory(defines.inventory.turret_ammo).get_item_count() if c<5 and not e.item_request_proxy then
   s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name="firearm-magazine"},items={in_inventory={{inventory=defines.inventory.turret_ammo,stack=0,count=mags-c}}}}}} end end
  if #set>=3 or #gh>0 then rcon.print("fights: "..#set.." turrets, "..live.." with a nest in reach, "..foes.." foes") return end end
 for _,g in pairs(gh) do g.destroy() end for _,e in pairs(set) do if not e.to_be_deconstructed() then e.order_deconstruction("player") end end for _,i in pairs(s.find_entities_filtered{type="item-entity",position=u.position,radius=34}) do if i.minable and not i.to_be_deconstructed() then i.order_deconstruction("player") end end rcon.print("takes up "..#set) return end
local all=near(at,tonumber(k.r)) local best,stand,bd for _,e in pairs(all) do e=e if e.type=="unit-spawner" or true then local d=D(e.position,home)*0.5+D(e.position,u.position) if e.type=="turret" then d=d+15 end if not bd or d<bd+60 then
 for a=0,330,30 do local p={x=e.position.x+27*math.cos(math.rad(a)),y=e.position.y+27*math.sin(math.rad(a))} local w=d+D(p,u.position)*0.5 if (not bd or w<bd) and #near(p,25.5)==0 then
  local ok,L=true,D(p,u.position) for q=0,L,6 do if #near({x=u.position.x+(p.x-u.position.x)*q/L,y=u.position.y+(p.y-u.position.y)*q/L},24)>0 then ok=false break end end
  if ok then best,stand,bd=e,p,w end end end end end end
local function go(p) if D(u.position,p)>4 and not (moving and D(u.autopilot_destination,p)<4) then u.autopilot_destination=p end return D(u.position,p)<=4 end
if #all>0 and not best then rcon.print("no safe way to any of "..#all) go(home) return end if not best then if go(home) and k.done then u.entity_label=k.done end rcon.print("no nest left in the round") return end
local hurt=u.get_health_ratio()<0.5 local L=u.get_logistic_point(defines.logistic_member_index.spidertron_requester) 
if hurt or T<tonumber(k.min or 8) or M<60 or (D(u.position,home)<6 and (T<n or M<200 or u.get_health_ratio()<0.95)) then go(home) rcon.print("home: hp "..string.format("%.2f",u.get_health_ratio()).." turrets "..T.." rounds "..M) return end
local b=best.position local d=D(u.position,b) if #near(u.position,29)==0 then if not (moving and D(u.autopilot_destination,stand)<5) then u.autopilot_destination=stand end rcon.print("walks to "..best.name.." at "..math.floor(b.x)..","..math.floor(b.y).." "..math.floor(d)) return end
if moving and D(u.position,u.autopilot_destination)>4 and #near(u.position,25)==0 then rcon.print("comes up") return end u.autopilot_destination=nil
do local q for _,e in pairs(near(u.position,29)) do local w=D(e.position,u.position) if not q or w<q then q=w best=e end end b=best.position end
local c={} for x=-18,18,2 do for y=-18,18,2 do local p={x=math.floor(b.x)+x,y=math.floor(b.y)+y} local q=D(p,b) if q>=13 and q<=16.5 and D(p,u.position)<15 then
 if s.can_place_entity{name="gun-turret",position=p,force="player",build_check_type=defines.build_check_type.ghost_place or defines.build_check_type.manual_ghost,forced=true} and #near(p,9)==0 then c[#c+1]={p,D(p,u.position)} end end end end
table.sort(c,function(a,b) return a[2]<b[2] end) local m=0 for i=1,math.min(#c,n,T) do local g=s.create_entity{name="entity-ghost",inner_name="gun-turret",position=c[i][1],force="player",direction=0}
 if g then m=m+1 g.insert_plan={{id={name="firearm-magazine"},items={in_inventory={{inventory=defines.inventory.turret_ammo,stack=0,count=mags}}}}}
  for tx=-1,0 do for ty=-1,0 do local t=s.get_tile(c[i][1].x+tx,c[i][1].y+ty) if t.collides_with("item") or t.collides_with("water_tile") then s.create_entity{name="tile-ghost",inner_name="landfill",position={t.position.x,t.position.y},force="player"} end end end end end
rcon.print("sets "..m.." turrets by "..best.name.." at "..math.floor(b.x)..","..math.floor(b.y)) if m<4 then u.autopilot_destination=home end
