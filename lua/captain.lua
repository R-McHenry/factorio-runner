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
 local t=C.next=='vulcanus' and {carbon=2000,['processing-unit']=200,['low-density-structure']=200,['rocket-fuel']=200,['iron-plate']=300} or {['iron-plate']=300,['logistic-robot']=C.robots and 0 or 100,['rocket-fuel']=nil}
 ask('nauvis',50,t) local ok=rounds>=900 if C.next=='vulcanus' then ok=ok and v.get_item_count('carbon')>=(mins>45 and 900 or 1900) and v.get_item_count('low-density-structure')>=50 and v.get_item_count('rocket-fuel')>=50 end
 if mins>=6 and (ok or (mins>90 and rounds>=700)) then local n=C.next C.next=n=='vulcanus' and 'fulgora' or 'vulcanus' go(n) return end
elseif where=='vulcanus' then ask('vulcanus',100,{['metallurgic-science-pack']=3000}) local have=v.get_item_count('metallurgic-science-pack')
 if rounds<650 or mins>=60 or (have>=900 and mins>=25) then go('nauvis') return end
elseif where=='fulgora' then ask('fulgora',100,{['electromagnetic-science-pack']=3000,['advanced-circuit']=4000,['low-density-structure']=400,['processing-unit']=300})
 if rounds<650 or free<=3 or mins>=60 then go('nauvis') return end end
rcon.print('captain: '..where..' '..math.floor(mins)..' min, next '..C.next..', rounds '..rounds..', free '..free)
