-- a rocket loaded by hand: [on=PLANET] platform=P x=X y=Y ITEM=N ...   Called every minute.
-- The silo's own loading sends full tonnes of one item only. This asks the robots (an item request on the standing rocket's hold) for a mixed load of
-- what the hub of P still lacks, once the stock can fill the tonne or holds all that is missing, and launches when they have brought it.
-- the later loads, put on two lines the plan calls anyway
do local a,L=ARGS.kv,storage.leg or 1 local function set(t) for k in pairs(a) do if prototypes.item[k] then a[k]=nil end end for k,n in pairs(t) do a[k]=n end a.leg=tostring(L) end
 if a.leg=="32" and L==36 then set{["electric-engine-unit"]="200",["solar-panel"]="40"} elseif a.leg=="30" and L==38 then set{["steel-plate"]="1000",["stone-brick"]="500",["processing-unit"]="260",pipe="70",["low-density-structure"]="70",["rocket-fuel"]="70"}
 elseif a.leg=="30" and (L==48 or L==52) then a.on="gleba" a.x="6.5" a.y="-17.5" set{["agricultural-science-pack"]=tostring(math.max(1,game.surfaces.gleba.find_logistic_network_by_position({7,-2},"player").get_item_count("agricultural-science-pack")))}
 elseif a.leg=="30" and L==42 then set{["advanced-circuit"]="1000"} elseif a.leg=="32" and L==44 then set{["solar-panel"]="27",["logistic-robot"]="10",thruster="1",pipe="10"} end end
if ARGS.kv.leg and (storage.leg or 1)~=tonumber(ARGS.kv.leg) then return end
-- the wait over Vulcanus at leg 12 cost her the thruster and all spare deck: they ride along
if ARGS.kv.leg=="12" then ARGS.kv["space-platform-foundation"]="30" ARGS.kv.thruster="1" ARGS.kv.pipe="8" ARGS.kv["pipe-to-ground"]="2" ARGS.kv["solar-panel"]="1" end
if ARGS.kv.leg=="24" then ARGS.kv["construction-robot"]="10" ARGS.kv["space-platform-foundation"]="30" end      -- the spider's robots stayed behind when it folded
if ARGS.kv.leg=="32" then local a=ARGS.kv a["requester-chest"]="5" a["passive-provider-chest"]="5" a["assembling-machine-2"]="2" a["electric-furnace"]="1" a.substation="1" end      -- for the biochambers
if ARGS.kv.leg=="30" then ARGS.kv.landfill="12" end
local kv,p=ARGS.kv,nil for _,q in pairs(game.forces.player.platforms) do if q.name==kv.platform then p=q end end
if not (p and p.hub and p.space_location and p.space_location.name==(kv.on or "nauvis")) then return end
-- a timetable of one stop is home alone (unload.lua sets it when the hold is empty): that trip is over and nothing more is loaded for it
if not kv.on and (not p.schedule or #p.schedule.records<2) then return end
local x,y=tonumber(kv.x),tonumber(kv.y) local s=game.surfaces[kv.on or "nauvis"]
local silo=s.find_entities_filtered{position={x,y},radius=1,type="rocket-silo"}[1] if not silo then return end
local inv=silo.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) if not inv then rcon.print("no rocket stands, parts "..silo.rocket_parts) return end
local asked for _,c in pairs(s.find_entities_filtered{type="item-request-proxy",position=silo.position}) do if c.proxy_target==silo then asked=c end end
local held=inv.get_contents()
if asked then rcon.print("robots bring") return end
if #held>0 then local ok=silo.launch_rocket{type=defines.cargo_destination.station,station=p.hub} local o={} for _,v in pairs(held) do o[#o+1]=v.name.."="..v.count end rcon.print((ok and "up: " or "not ready: ")..table.concat(o," ")) return end
local hub,net=p.hub.get_inventory(defines.inventory.hub_main),(s.find_logistic_network_by_position(silo.position,"player") or kv.on=="gleba" and s.find_logistic_network_by_position({7,-2},"player")) if not net then rcon.print("no network") return end
local miss={} for k,n in pairs(kv) do k=k:gsub('"',"") if prototypes.item[k] and tonumber(n) and k~="on" and k~="leg" then local m=tonumber(n)-hub.get_item_count(k) if m>0 then miss[#miss+1]={k,m,prototypes.item[k].weight} end end end
if #miss==0 then rcon.print("all aboard") return end
table.sort(miss,function(a,b) if a[2]*a[3]==b[2]*b[3] then return a[1]<b[1] end return a[2]*a[3]>b[2]*b[3] end)
local kg,slots,plans,all,o=1e6,#inv,{},true,{} local lacks={}
for _,m in ipairs(miss) do local st=prototypes.item[m[1]].stack_size local n=math.min(m[2],net.get_item_count(m[1]),math.floor(kg/m[3]),slots*st)
 if n<m[2] then all=false lacks[#lacks+1]=m[1].."="..(m[2]-n) end
 if n>0 then kg=kg-n*m[3] o[#o+1]=m[1].."="..n local spots={} while n>0 do local c=math.min(n,st) spots[#spots+1]={inventory=defines.inventory.rocket_silo_attached_cargo_unit,stack=#inv-slots,count=c} n=n-c slots=slots-1 end
  plans[#plans+1]={id={name=m[1],quality="normal"},items={in_inventory=spots}} end end
if not all and kg>1.5e5 and slots>1 then rcon.print("waits: "..table.concat(lacks," ")) return end
s.create_entity{name="item-request-proxy",position=silo.position,force="player",target=silo,modules=plans} rcon.print("asked: "..table.concat(o," ").." ; "..math.floor(kg/1000).." kg free")
