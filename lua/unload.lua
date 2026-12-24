-- the raft over a planet: platform=P over=PLANET x=X y=Y first=ITEM:N,... home=PLANET goods=ITEM,...   Called every minute.
-- no landing pad below: one pod with FIRST goes to x,y, once. A pad below takes what it asks for by itself; when the hub holds none of GOODS the raft's timetable is home alone.
local kv,p=ARGS.kv,nil for _,q in pairs(game.forces.player.platforms) do if q.name==kv.platform then p=q end end
if not (p and p.hub and p.space_location and p.space_location.name==kv.over) then return end
local s,inv=game.planets[kv.over].surface,p.hub.get_inventory(defines.inventory.hub_main)
if s.count_entities_filtered{name="cargo-landing-pad"}==0 then
 if inv.get_item_count("cargo-landing-pad")==0 then return end
 local pod=p.hub.create_cargo_pod() if not pod then rcon.print("no pod now") return end local pi,o=pod.get_inventory(defines.inventory.cargo_unit),{}
 for k,n in kv.first:gsub('"',""):gmatch("([%w-]+):(%d+)") do local m=math.min(tonumber(n),inv.get_item_count(k)) if m>0 then m=pi.insert{name=k,count=m} inv.remove{name=k,count=m} o[#o+1]=k.."="..m end end
 pod.cargo_pod_destination={type=defines.cargo_destination.surface,surface=s,position={tonumber(kv.x),tonumber(kv.y)},land_at_exact_position=true} rcon.print("first pod: "..table.concat(o," ")) return end
-- the pad takes what it asks for and the rest is surplus: when nothing of GOODS has left the hold for two calls she goes, for every minute costs rounds
local sum,left=0,{} for k in kv.goods:gsub('"',""):gmatch("[%w-]+") do local n=inv.get_item_count(k) if n>0 then left[#left+1]=k.."="..n sum=sum+n end end
local was=storage.hold_was or {} local still=(was.sum==sum and was.at and game.tick-was.at<9000) and (was.still or 0)+1 or 0 storage.hold_was={sum=sum,at=game.tick,still=still}
if sum>0 and still<2 then rcon.print("waits for "..table.concat(left," ")) return end
p.schedule={current=1,records={{station=kv.home,wait_conditions={{type="inactivity",compare_type="and",ticks=60*36000}},allows_unloading=true}}} p.paused=false rcon.print("all down, home")
