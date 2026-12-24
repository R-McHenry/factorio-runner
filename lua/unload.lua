-- the raft's cargo goes down by itself: while platform=P stands over=PLANET, pods of ten stacks each to x=X y=Y until none of ITEM=N ... is owed; then its timetable is home=PLANET alone.
-- what was sent is counted by the hub: it sends what it still holds of the list, and leaves when it holds none (a pod it cannot make now waits for the next call)
local kv,p=ARGS.kv,nil for _,q in pairs(game.forces.player.platforms) do if q.name==kv.platform then p=q end end
if not (p and p.hub and p.space_location and p.space_location.name==kv.over) then return end
local s,hub=game.planets[kv.over].surface,p.hub local inv=hub.get_inventory(defines.inventory.hub_main) local sent,pods={},0
for try=1,8 do local list={} for k,n in pairs(kv) do if prototypes.item[k] and inv.get_item_count(k)>0 and (k~="carbon" or (inv.get_item_count(k)>tonumber(kv.keep or 60))) then list[#list+1]=k end end
 if #list==0 then local r={{station=kv.home,wait_conditions={{type="inactivity",compare_type="and",ticks=60*36000}},allows_unloading=true}} p.schedule={current=1,records=r} p.paused=false rcon.print("all down in "..pods.." pods, home") return end
 table.sort(list) local pod=hub.create_cargo_pod() if not pod then rcon.print("no pod now, "..#list.." kinds left") return end pods=pods+1
 local pi=pod.get_inventory(defines.inventory.cargo_unit)
 for _,k in ipairs(list) do local n=math.min(tonumber(kv[k]),inv.get_item_count(k)) if k=="carbon" then n=math.min(n,inv.get_item_count(k)-tonumber(kv.keep or 60)) end local m=n>0 and pi.insert{name=k,count=n} or 0 if m>0 then inv.remove{name=k,count=m} sent[k]=(sent[k] or 0)+m end end
 pod.cargo_pod_destination={type=defines.cargo_destination.surface,surface=s,position={tonumber(kv.x)+3*try,tonumber(kv.y)},land_at_exact_position=true} end
rcon.print("sent "..serpent.line(sent))
