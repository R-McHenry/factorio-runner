-- the spidertron's errands on Gleba, one step a call (each minute), all with its own robots and as a player's orders would be: nothing is made.
-- ARGS x=X y=Y (home) yumako=N jellynut=M (what it fetches when home has less than LOW of either) low=60 eggs=E (a raid on an egg nest while home has fewer, once biochambers are known) nest=x,y (which nest)
local kv=ARGS.kv local f=game.forces.player local s=game.planets.gleba.surface local e=s and s.find_entities_filtered{name='spidertron'}[1] if not e then rcon.print('no spider here') return end
local G=storage.gw or {} storage.gw=G local T=e.get_inventory(defines.inventory.spider_trunk) local hx,hy=tonumber(kv.x),tonumber(kv.y) local P=e.position
local home=math.abs(P.x-hx)<8 and math.abs(P.y-hy)<8
local function say(t) rcon.print(string.format('%s (%d,%d; yumako %d jellynut %d eggs %d turrets %d mags %d)',t,P.x,P.y,T.get_item_count('yumako'),T.get_item_count('jellynut'),T.get_item_count('pentapod-egg'),T.get_item_count('gun-turret'),T.get_item_count('firearm-magazine'))) end
local function go(x,y,why) e.autopilot_destination={x,y} G.still=0 say(why..' to '..math.floor(x)..','..math.floor(y)) end
if e.autopilot_destination then if math.abs(e.speed)<0.01 then G.still=(G.still or 0)+1 if G.still>=2 then G.still=0 local d=e.autopilot_destination e.autopilot_destination={P.x+math.random(-25,25),P.y+math.random(-25,25)} e.add_autopilot_destination(d) return say('stuck, goes round') end end return say('walks') end
local known=function(n) return f.technologies[n].researched end
local net=s.find_logistic_network_by_position({hx,hy},'player') local function have(n) return net and net.get_item_count(n) or 0 end
if home then for _,n in pairs{'yumako','jellynut','pentapod-egg','spoilage','yumako-seed','jellynut-seed','iron-ore','copper-ore','stone','iron-bacteria','copper-bacteria','pentapod-egg','wood'} do local st local I=T for i=1,#I do local c=I[i] if c.valid_for_read and c.name==n then local got=net and net.insert(c) or 0 if got>0 then c.count=c.count-got end end end end end
-- the raid
if G.raid then local R=G.raid
 if home then G.raid=nil return say('home from the raid') end
 local nest=s.find_entities_filtered{type={'unit-spawner'},position=P,radius=32} local tur=s.find_entities_filtered{name='gun-turret',position=P,radius=32}
 local gh=s.find_entities_filtered{name='entity-ghost',position=P,radius=32}
 if not R.laid then local dx,dy=R.x-P.x,R.y-P.y local d=math.sqrt(dx*dx+dy*dy) for i=0,5 do local a=i%3 local b=math.floor(i/3) local q={x=P.x+dx/d*(5+2.5*b)-dy/d*(a-1)*2.5,y=P.y+dy/d*(5+2.5*b)+dx/d*(a-1)*2.5}
   local c=s.find_non_colliding_position('gun-turret',q,4,.5) if c then s.create_entity{name='entity-ghost',inner_name='gun-turret',position=c,force=f,insert_plan={{id={name='firearm-magazine'},items={in_inventory={{inventory=defines.inventory.turret_ammo,stack=0,count=10}}}}}} end end R.laid=game.tick return say('lays six turrets by the nest') end
 if #nest>0 and game.tick-R.laid<60*60*12 then return say('nest stands, turrets '..#tur..' ghosts '..#gh) end
 local n=0 for _,g in pairs(gh) do g.destroy() end for _,i in pairs(s.find_entities_filtered{type='item-entity',position=P,radius=40}) do if i.stack.name=='pentapod-egg' then n=n+i.stack.count if not i.to_be_deconstructed() then i.order_deconstruction(f) end end end
 for _,t in pairs(tur) do if not t.to_be_deconstructed() then t.order_deconstruction(f) end end if n>0 or #tur>0 then return say('gathers '..n..' eggs and '..#tur..' turrets') end
 return go(hx,hy,'homeward from the nest') end
if known('biochamber') and have('pentapod-egg')+T.get_item_count('pentapod-egg')<tonumber(kv.eggs or 0) and T.get_item_count('gun-turret')>=6 and T.get_item_count('firearm-magazine')>=60 and T.get_item_count('jellynut')==0 then
 local b,bd for _,n in pairs(s.find_entities_filtered{type='unit-spawner'}) do local d=(n.position.x-P.x)^2+(n.position.y-P.y)^2 if n.name=='gleba-spawner' then d=d/9 end if not bd or d<bd then b,bd=n,d end end
 if b then local dx,dy=P.x-b.position.x,P.y-b.position.y local d=math.sqrt(dx*dx+dy*dy) G.raid={x=b.position.x,y=b.position.y} return go(b.position.x+dx/d*19,b.position.y+dy/d*19,'to the nest '..b.name) end end
-- the harvest
local want if not known('agriculture') then want='iron-stromatolite' elseif T.get_item_count('yumako')<tonumber(kv.yumako) and (G.trip or have('yumako')<tonumber(kv.low)) then want='yumako-tree' elseif T.get_item_count('jellynut')<tonumber(kv.jellynut) and (G.trip or have('jellynut')<tonumber(kv.low)) then want='jellystem' elseif not known('heating-tower') and G.trip then want='copper-stromatolite' end
if home and want then G.trip=true elseif not want then G.trip=nil if home then return say('waits at home') end return go(hx,hy,'homeward') end
local near=s.find_entities_filtered{name=want,position=P,radius=17} local need=want=='yumako-tree' and math.ceil((tonumber(kv.yumako)-T.get_item_count('yumako'))/50) or want=='jellystem' and math.ceil((tonumber(kv.jellynut)-T.get_item_count('jellynut'))/50) or 1
if #near>0 then local m=0 for _,t in pairs(near) do if t.to_be_deconstructed() then m=m+1 end end for _,t in pairs(near) do if m<need and not t.to_be_deconstructed() then t.order_deconstruction(f) m=m+1 end end if m>0 then return say('picks '..m..' '..want) end end
local b,bd for _,t in pairs(s.find_entities_filtered{name=want}) do local d=(t.position.x-P.x)^2+(t.position.y-P.y)^2 if not bd or d<bd then b,bd=t,d end end
if b then go(b.position.x,b.position.y,'to '..want) else say('no '..want..' known') end
