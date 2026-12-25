-- (before all: a watch on the boilers. Hands and drills stop with the power, so empty boilers never fill again by themselves: robots bring rocket fuel into them)
do local s=game.surfaces.nauvis local E={} local B=s.find_entities_filtered{name='boiler',force='player'} for _,b in pairs(B) do if b.get_fuel_inventory().is_empty() then E[#E+1]=b end end
if #E>=5 then local k=0 for _,b in pairs(E) do if #s.find_entities_filtered{type='item-request-proxy',position=b.position,radius=.6}==0 then s.create_entity{name='item-request-proxy',position=b.position,force='player',target=b,modules={{id={name='rocket-fuel',quality='normal'},items={in_inventory={{inventory=b.get_fuel_inventory().index,stack=0,count=5}}}}}} k=k+1 end end rcon.print('BOILERS EMPTY '..#E..', fuel asked for '..k) end end
-- (then the research queue, as fillq.lua does it)
;(function()
-- the research queue kept to what the packs in stock can pay for: first=a,b,c are taken first when they can be paid; else the cheapest open one.  Never an agricultural, cryogenic or promethium one
local f=game.forces.player local net=game.surfaces.nauvis.find_logistic_network_by_position({30,-3},'player') local stock={}
local function have(n) if not stock[n] then stock[n]=net.get_item_count(n) end return stock[n] end
local small={['automation-science-pack']=8,['logistic-science-pack']=8}
local function can(t,most) if t.prototype.research_trigger or t.researched or not t.enabled then return false end for _,p in pairs(t.prerequisites) do if not p.researched then return false end end
 for _,i in pairs(t.research_unit_ingredients) do if have(i.name)<(most and 120 or small[i.name] or 15) then return false end end return true end
local first={} for n in ('scrap-recycling-productivity,processing-unit-productivity,worker-robots-speed-6,inserter-capacity-bonus-5'):gmatch('[^,]+') do first[#first+1]=n end
local L={} for k,n in ipairs(first) do local t=f.technologies[n] if t and can(t,true) then L[#L+1]={n,-100000+k} end end
for n,t in pairs(f.technologies) do if can(t,true) then L[#L+1]={n,t.research_unit_count*(t.research_unit_energy/60+10)*(#t.research_unit_ingredients)} end end
table.sort(L,function(a,b) return a[2]<b[2] end)
local cur=f.current_research local q,o={},{} if cur and can(cur) and not ARGS.kv.now then o[1]=cur.name q[cur.name]=true end
for _,x in ipairs(L) do if not q[x[1]] and #o<7 then q[x[1]]=true o[#o+1]=x[1] end end
if #o==0 then  return end
f.research_queue=o 

end)()
-- (first, on Fulgora, what fvoid.lua does)
do
-- Fulgora's void recyclers ask for what lies most over its mark, so that the stores never fill and scrap keeps moving (called with the captain)
local s=game.surfaces.fulgora local f=game.forces.player local net=s.find_logistic_network_by_position({-46,-100},'player')
local keep={['processing-unit']=2500,['stone']=2500,['battery']=2000,['electronic-circuit']=2000,['copper-plate']=7000,['steel-plate']=2500,['copper-cable']=1000,['iron-plate']=2000,['low-density-structure']=4000,['iron-gear-wheel']=1000,['advanced-circuit']=2500,['concrete']=1500,['solid-fuel']=1500,['stone-brick']=2500,['plastic-bar']=2500,['ice']=1500,['iron-ore']=500,['pipe']=1000}
local over={} for k,n in pairs(keep) do local c=net.get_item_count(k) if c>n then over[#over+1]={k,c/n} end end table.sort(over,function(a,b) return a[2]>b[2] end)
local V={} for _,r in pairs(s.find_entities_filtered{name='recycler',force='player'}) do
 local c=s.find_entities_filtered{name='requester-chest',area={{r.position.x-2,r.position.y+1.5},{r.position.x+2,r.position.y+4}}}[1]
 if c then local p=c.get_logistic_point(defines.logistic_member_index.logistic_container) local x=p.sections[1] local scrap=false for i=1,x.filters_count do local q=x.filters[i] if q and q.value and q.value.name=='scrap' then scrap=true end end
  if not scrap and r.position.y>-115 then V[#V+1]={r=r,c=c,x=x} end end end
local o='' for i,v in ipairs(V) do local w=over[i] or (#over>0 and over[(i-1)%#over+1]) or nil
 for _,h in pairs(s.find_entities_filtered{type='inserter',area={{v.c.position.x-.6,v.c.position.y-1.6},{v.c.position.x+.6,v.c.position.y-.4}}}) do local b=h.get_or_create_control_behavior() b.connect_to_logistic_network=false end
 for j=v.x.filters_count,1,-1 do v.x.clear_slot(j) end if w then v.x.set_slot(1,{value={type='item',name=w[1],quality='normal',comparator='='},min=200}) o=o..w[1]..' ' end end
end
-- the ship led without a hand on it, called every two minutes: home (load) -> Vulcanus (carbon down, packs up) -> home -> Fulgora (packs, circuits, light frames up) -> home ...
-- It only sets what a player sets on the platform's screens: the hub's asking list and the schedule. go=vulcanus|fulgora|nauvis sends it at once; off=yes stops the leading.
local f=game.forces.player storage.captain=storage.captain or {next='fulgora',since=game.tick,at='?'} local C=storage.captain
if ARGS.kv.off then C.off=ARGS.kv.off=='yes' end if ARGS.kv.next then C.next=ARGS.kv.next end
local p for _,q in pairs(f.platforms) do if q.name=='ship' then p=q end end local h=p.hub local v=h.get_inventory(1)
local where=p.space_location and p.space_location.name or 'under way'
if where~=C.at then C.at=where C.since=game.tick C.asked=nil end local mins=(game.tick-C.since)/3600
local rounds=v.get_item_count('firearm-magazine')+2*v.get_item_count('piercing-rounds-magazine') local free=v.count_empty_stacks()
local function ask(from,least,t) if C.asked then return end C.asked=true local L,sec=h.get_logistic_sections() for _,s in pairs(L.sections) do if s.group=='list-ship' then sec=s end end sec=sec or L.add_section('list-ship') for i=sec.filters_count,1,-1 do sec.clear_slot(i) end local i=0 for k,n in pairs(t) do if n>0 then i=i+1 sec.set_slot(i,{value={type='item',name=k,quality='normal',comparator='='},min=n,import_from=from,minimum_delivery_count=math.min(least,n)}) end end end
local function clear() C.asked=nil ask('nauvis',1,{}) C.asked=nil end
local function go(to) clear() p.schedule={current=1,records={{station=to}}} p.paused=false rcon.print('captain: '..where..' -> '..to..' rounds '..rounds..' free '..free..' after '..math.floor(mins)..' min') end
if ARGS.kv.go then go(ARGS.kv.go) return end
if C.off then rcon.print('captain off') return end
if where=='nauvis' then
 local t=C.next=='vulcanus' and {carbon=2000,['rocket-fuel']=150,['processing-unit']=100,['low-density-structure']=100,['iron-plate']=1000} or {['iron-plate']=1000,['construction-robot']=C.gleba and 10 or 0}
 ask('nauvis',50,t) local ok=rounds>=1300 if C.next=='vulcanus' then ok=ok and v.get_item_count('carbon')>=(mins>45 and 900 or 1900) and v.get_item_count('rocket-fuel')>=90 end
 if mins>=6 and (ok or (mins>90 and rounds>=700)) then local n=C.next C.next=n=='vulcanus' and 'fulgora' or 'vulcanus' go(n) return end
elseif where=='vulcanus' then ask('vulcanus',100,{['metallurgic-science-pack']=3000,['construction-robot']=C.gleba and 8 or 0}) local have=v.get_item_count('metallurgic-science-pack')
 if rounds<650 or mins>=60 or (have>=900 and mins>=25) then go('nauvis') return end
elseif where=='fulgora' then ask('fulgora',100,{['electromagnetic-science-pack']=2000,['low-density-structure']=1900,['processing-unit']=300,['medium-electric-pole']=C.g2 and 8 or 0,['fast-inserter']=C.g2 and 8 or 0,['passive-provider-chest']=C.g2 and 3 or 0,['spidertron']=C.gleba and 1 or 0,['construction-robot']=C.gleba and 8 or 0,['assembling-machine-2']=C.gleba and 2 or 0})
 if rounds<650 or free<=3 or mins>=60 then go('nauvis') return end end
if where=='gleba' and rounds<500 then go('nauvis') return end
rcon.print('captain: '..where..' '..math.floor(mins)..' min, next '..C.next..', rounds '..rounds..', free '..free)
