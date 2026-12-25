-- (first, on Fulgora, what fvoid.lua does)
do
-- Fulgora's void recyclers ask for what lies most over its mark, so that the stores never fill and scrap keeps moving (called with the captain)
local s=game.surfaces.fulgora local f=game.forces.player local net=s.find_logistic_network_by_position({-46,-100},'player')
local keep={['processing-unit']=2500,['stone']=2500,['battery']=2000,['electronic-circuit']=2000,['copper-plate']=4000,['steel-plate']=2500,['copper-cable']=1000,['iron-plate']=2000,['low-density-structure']=2000,['iron-gear-wheel']=1000,['advanced-circuit']=2500,['concrete']=1500,['solid-fuel']=1500,['stone-brick']=2500,['plastic-bar']=2500,['ice']=1500,['iron-ore']=500,['pipe']=1000}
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
local function ask(from,least,t) if C.asked then return end C.asked=true local L,sec=h.get_logistic_sections() for _,s in pairs(L.sections) do if s.group=='list-ship' then sec=s end end sec=sec or L.add_section('list-ship') for i=sec.filters_count,1,-1 do sec.clear_slot(i) end local i=0 for k,n in pairs(t) do i=i+1 sec.set_slot(i,{value={type='item',name=k,quality='normal',comparator='='},min=n,import_from=from,minimum_delivery_count=math.min(least,n)}) end end
local function clear() C.asked=nil ask('nauvis',1,{}) C.asked=nil end
local function go(to) clear() p.schedule={current=1,records={{station=to}}} p.paused=false rcon.print('captain: '..where..' -> '..to..' rounds '..rounds..' free '..free..' after '..math.floor(mins)..' min') end
if ARGS.kv.go then go(ARGS.kv.go) return end
if C.off then rcon.print('captain off') return end
if where=='nauvis' then
 local t=C.next=='vulcanus' and {carbon=2000,['processing-unit']=200,['low-density-structure']=200,['rocket-fuel']=200,['iron-plate']=1000} or {['iron-plate']=1000,['logistic-robot']=C.robots and 0 or 100,['rocket-fuel']=nil}
 ask('nauvis',50,t) local ok=rounds>=1300 if C.next=='vulcanus' then ok=ok and v.get_item_count('carbon')>=(mins>45 and 900 or 1900) and v.get_item_count('low-density-structure')>=50 and v.get_item_count('rocket-fuel')>=50 end
 if mins>=6 and (ok or (mins>90 and rounds>=700)) then local n=C.next C.next=n=='vulcanus' and 'fulgora' or 'vulcanus' go(n) return end
elseif where=='vulcanus' then ask('vulcanus',100,{['metallurgic-science-pack']=3000}) local have=v.get_item_count('metallurgic-science-pack')
 if rounds<650 or mins>=60 or (have>=900 and mins>=25) then go('nauvis') return end
elseif where=='fulgora' then ask('fulgora',100,{['electromagnetic-science-pack']=3000,['advanced-circuit']=3000,['plastic-bar']=2000,['processing-unit']=900})
 if rounds<650 or free<=3 or mins>=60 then go('nauvis') return end end
rcon.print('captain: '..where..' '..math.floor(mins)..' min, next '..C.next..', rounds '..rounds..', free '..free)
