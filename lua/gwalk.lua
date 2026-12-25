-- the spidertron's errands on Gleba, one step a call (each minute), all with its own robots and as a player's orders would be: nothing is made.
-- ARGS x=X y=Y (home) yumako=N jellynut=M (what it fetches when home has less than LOW of either) low=60 eggs=E (a raid on an egg nest while home has fewer, once biochambers are known) nest=x,y (which nest)
local kv=ARGS.kv local f=game.forces.player local s=game.planets.gleba.surface local e=s and s.find_entities_filtered{name='spidertron'}[1] if not e then rcon.print('no spider here') return end
if e.get_health_ratio()<.5 and not e.autopilot_destination then storage.gw=nil end local G=storage.gw or {} storage.gw=G local T=e.get_inventory(defines.inventory.spider_trunk) local hx,hy=tonumber(kv.x),tonumber(kv.y) local P=e.position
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
 if not R.spots then G.raid=nil return end if not R.laid then for i,q in ipairs(R.spots) do s.create_entity{name='entity-ghost',inner_name='gun-turret',position=q,force=f} end R.laid=game.tick return say('lays six turrets by the nest') end
 for _,t in pairs(tur) do if #nest>0 and t.get_inventory(defines.inventory.turret_ammo).is_empty() and #s.find_entities_filtered{name='item-request-proxy',position=t.position,radius=.7}==0 then s.create_entity{name='item-request-proxy',position=t.position,force=f,target=t,modules={{id={name='firearm-magazine'},items={in_inventory={{inventory=defines.inventory.turret_ammo,stack=0,count=10}}}}}} end end
 if #nest>0 and game.tick-R.laid<60*60*12 then return say('nest stands, turrets '..#tur..' ghosts '..#gh) end
 local n=0 for _,g in pairs(gh) do g.destroy() end for _,i in pairs(s.find_entities_filtered{type='item-entity',position=P,radius=40}) do if i.stack.name=='pentapod-egg' then n=n+i.stack.count if not i.to_be_deconstructed() then i.order_deconstruction(f) end end end
 for _,t in pairs(tur) do if not t.to_be_deconstructed() then t.order_deconstruction(f) end end if n>0 or #tur>0 then return say('gathers '..n..' eggs and '..#tur..' turrets') end
 if T.get_item_count('pentapod-egg')<tonumber(kv.eggs) and game.tick-(R.first or game.tick)<60*60*8 then R.first=R.first or game.tick G.raid=nil G.more=R.first else G.raid=nil G.more=nil G.back=true return go(hx,hy,'homeward from the nest') end end
if G.back then if home then G.back=nil else return go(hx,hy,'homeward') end end
if known('biochamber') and (G.more or home and (function() local n=0 for _,c in pairs(s.find_entities_filtered{type='logistic-container',force=f}) do n=n+c.get_item_count('nutrients') end return n>=35 end)()) and have('pentapod-egg')+T.get_item_count('pentapod-egg')<tonumber(kv.eggs or 0) and T.get_item_count('gun-turret')>=6 and T.get_item_count('firearm-magazine')>=60 and T.get_item_count('jellynut')==0 then
 local all=s.find_entities_filtered{type='unit-spawner'} local C={} for _,n in pairs(all) do local c=0 for _,m in pairs(all) do if (m.position.x-n.position.x)^2+(m.position.y-n.position.y)^2<100*100 then c=c+1 end end local d=(n.position.x-P.x)^2+(n.position.y-P.y)^2 if c==1 and n.name=='gleba-spawner-small' and (n.position.x-hx)^2+(n.position.y-hy)^2<380^2 then C[#C+1]={d=d,n=n} end end table.sort(C,function(u,v) return u.d<v.d end)
 for _,cand in ipairs(C) do local n=cand.n.position local best,bc,bs for a=0,11 do local dx,dy=math.cos(a*math.pi/6),math.sin(a*math.pi/6) local spots={} for u=11,16 do for v=-8,8 do local q={x=math.floor(n.x+dx*u-dy*v),y=math.floor(n.y+dy*u+dx*v)} if #spots<6 and s.can_place_entity{name='gun-turret',position=q,force=f,build_check_type=defines.build_check_type.manual} then local ok=true for _,z in pairs(spots) do if math.abs(z.x-q.x)<2 and math.abs(z.y-q.y)<2 then ok=false end end if ok then spots[#spots+1]=q end end end end
   local at={n.x+dx*22,n.y+dy*22} local d=(at[1]-P.x)^2+(at[2]-P.y)^2 if #spots>=5 and (not bc or d<bc) then best,bc,bs=at,d,spots end end
  if best then G.raid={x=n.x,y=n.y,first=G.more,spots=bs} return go(best[1],best[2],'to the nest '..cand.n.name) end end if home then say('no lone nest with ground beside it') else G.more=nil return go(hx,hy,'homeward') end end
-- the harvest
local want if not known('agriculture') then want='iron-stromatolite' elseif T.get_item_count('yumako')<tonumber(kv.yumako) and (G.trip or have('yumako')<tonumber(kv.low)) then want='yumako-tree' elseif T.get_item_count('jellynut')<tonumber(kv.jellynut) and (G.trip or have('jellynut')<tonumber(kv.low)) then want='jellystem' elseif not known('heating-tower') and G.trip then want='copper-stromatolite' end
if home and want then G.trip=true elseif not want then G.trip=nil if home then return say('waits at home') end return go(hx,hy,'homeward') end
local near=s.find_entities_filtered{name=want,position=P,radius=17} local need=want=='yumako-tree' and math.ceil((tonumber(kv.yumako)-T.get_item_count('yumako'))/50) or want=='jellystem' and math.ceil((tonumber(kv.jellynut)-T.get_item_count('jellynut'))/50) or 1
if #near>0 then local m=0 for _,t in pairs(near) do if t.to_be_deconstructed() then m=m+1 end end for _,t in pairs(near) do if m<need and not t.to_be_deconstructed() then t.order_deconstruction(f) m=m+1 end end if m>0 then return say('picks '..m..' '..want) end end
local N={} for _,n in pairs(s.find_entities_filtered{type={'unit-spawner','turret'}}) do if n.force.name=='enemy' then N[#N+1]=n.position end end
local function dummy() end
local function safe(a,b) local dx,dy=b.x-a.x,b.y-a.y local l=dx*dx+dy*dy for _,n in pairs(N) do local u=l>0 and math.max(0,math.min(1,((n.x-a.x)*dx+(n.y-a.y)*dy)/l)) or 0 if (a.x+u*dx-n.x)^2+(a.y+u*dy-n.y)^2<75*75 then return false end end return true end
local b,bd local H={x=hx,y=hy} for _,t in pairs(s.find_entities_filtered{name=want}) do local q=t.position local d=math.sqrt((q.x-P.x)^2+(q.y-P.y)^2)+1.2*math.sqrt((q.x-hx)^2+(q.y-hy)^2)
 if (not bd or d-160<bd) and safe(P,q) and safe(q,H) then d=d-32*math.min(5,s.count_entities_filtered{name=want,position=q,radius=16}) if not bd or d<bd then b,bd=t,d end end end
if b then go(b.position.x,b.position.y,'to '..want) else say('no '..want..' known') end
