-- !ITEM: none of it is left in the hold.
-- @ITEM>N asks the network at the next planet's silo (kv.sx, kv.sy): she is called when her load lies there.
-- the raft's round, one leg at a time (storage.leg): each leg waits for what must be aboard at a planet, then sets her timetable to the next. ARGS.words: PLANET:ITEM>N,...:NEXT in order
-- &ITEM>N asks the network of Fulgora's little island.
-- iron plate is never waited for: her press eats it. rounds: 1,750 whatever is written, for with the whole camp aboard her hold is full at 1,830; over Vulcanus the pad may take what it asks for (sulfur, packs), which makes room
local p for _,q in pairs(game.forces.player.platforms) do if q.name==ARGS.kv.platform then p=q end end if not p then return end
local L=storage.leg or 1
if ARGS.words[32] then ARGS.words[30]=ARGS.words[30]:gsub("advanced%-circuit>","landfill>12,advanced-circuit>") ARGS.words[32]=ARGS.words[32]:gsub("logistic%-robot>","electric-furnace>1,requester-chest>5,passive-provider-chest>5,assembling-machine-2>2,substation>1,logistic-robot>") end
if ARGS.words[34] then ARGS.words[34]=ARGS.words[34]:gsub("!logistic%-robot","!piercing-rounds-magazine,!landfill,!assembling-machine-2,!requester-chest,!logistic-robot") end
if ARGS.words[24] then ARGS.words[24]=ARGS.words[24]:gsub("spidertron>1","spidertron>1,construction-robot>10") end
-- from leg 35 on the round is this one: the parts of a silo to Gleba, a ferry trip, agricultural packs to the labs
do local R="nauvis:firearm-magazine>2900" local GL="steel-plate>1000,stone-brick>500,processing-unit>260,pipe>70,low-density-structure>70,rocket-fuel>70"
 local N={R..":vulcanus","vulcanus:!space-science-pack,electric-engine-unit>200,solar-panel>40:nauvis",R..":fulgora","fulgora:"..GL..":nauvis",R..":gleba","gleba:"..GL:gsub(">%d+",""):gsub("([%w-]+)","!%1")..",!electric-engine-unit,!solar-panel:nauvis",
 R..",space-science-pack>1000,&electromagnetic-science-pack>700:fulgora","fulgora::nauvis",R..":vulcanus","vulcanus:!electromagnetic-science-pack,!space-science-pack,thruster>1,solar-panel>20:nauvis",
 R..",gleba-silo-ready>0:gleba","gleba:!solar-panel,!logistic-robot:nauvis",
 R..",gleba-packs>120:gleba","gleba:agricultural-science-pack>1:nauvis",R..":vulcanus","vulcanus:!agricultural-science-pack:nauvis",
 R..",gleba-packs>120:gleba","gleba:agricultural-science-pack>1:nauvis",R..":vulcanus","vulcanus:!agricultural-science-pack:nauvis"}
 for k,v in ipairs(N) do ARGS.words[34+k]=v end end
-- white=N of a leg `nauvis:...space-science-pack>N...`: with her rounds aboard the press makes white packs until N lie in the hold, then it is a press again (as white_on and white_off did by hand)
local W=tonumber((ARGS.words[L] or ""):match("[:,]space%-science%-pack>(%d+)")) or 0 local here=p.space_location and p.space_location.name=="nauvis"
do local m=p.surface.find_entities_filtered{name="assembling-machine-2",position={6.5,3.5},radius=1}[1] local h=p.surface.find_entities_filtered{type="inserter",position={4.5,3.5},radius=0.4}[1]
 local want=(here and p.hub.get_item_count("firearm-magazine")>=1760 and p.hub.get_item_count("space-science-pack")<W) and "space-science-pack" or "firearm-magazine"
 if m and h and m.get_recipe() and m.get_recipe().name~=want then for _,i in pairs(m.set_recipe(want) or {}) do p.hub.insert{name=i.name,count=i.count} end if h.held_stack.valid_for_read then p.hub.insert(h.held_stack) h.held_stack.clear() end
  for i=1,h.filter_slot_count do h.set_filter(i,nil) end for i,n in ipairs(want=="space-science-pack" and {"iron-plate","carbon","ice"} or {"iron-plate"}) do h.set_filter(i,{name=n,quality="normal",comparator="="}) end
  h.get_or_create_control_behavior().circuit_condition={first_signal={type="item",name=want},comparator="<",constant=want=="space-science-pack" and W or 1800} rcon.print("press: "..want) end end
local w=ARGS.words[L] if not w then rcon.print("round done") return end
local at,cond,nxt=w:gsub('"',""):match("^([%w-]+):(.*):([%w-]+)$")
if not (p.space_location and p.space_location.name==at) then rcon.print("leg "..L..": not at "..at) return end
local miss={} local net=ARGS.kv.sx and game.surfaces.vulcanus.find_logistic_network_by_position({tonumber(ARGS.kv.sx),tonumber(ARGS.kv.sy)},"player") local isle=game.surfaces.fulgora and game.surfaces.fulgora.find_logistic_network_by_position({-51,-95},"player") for a,i,n in cond:gmatch("([@&]?)([%w-]+)>(%d+)") do if i=="firearm-magazine" then n=L==25 and "1400" or "1750" elseif i=="iron-plate" then n="0" elseif i=="pipe" and L<35 then n="50" end local h=i=="rocket-silo-ready" and #game.surfaces.fulgora.find_entities_filtered{type="rocket-silo",force="player"} or i=="gleba-packs" and game.surfaces.gleba.find_logistic_network_by_position({7,-2},"player").get_item_count("agricultural-science-pack") or i=="gleba-silo-ready" and #game.surfaces.gleba.find_entities_filtered{type="rocket-silo",force="player"} or a=="@" and net.get_item_count(i) or a=="&" and (isle and isle.get_item_count(i) or 0) or a=="" and p.hub.get_item_count(i) if h<tonumber(n) then miss[#miss+1]=i.."="..(tonumber(n)-h) end end
if ARGS.words[L]:find("space-science-pack>",1,true) and p.hub.get_item_count("space-science-pack")<W then rcon.print("white "..p.hub.get_item_count("space-science-pack")) end
for i in cond:gmatch('!([%w-]+)') do local h=p.hub.get_item_count(i) if h>0 then miss[#miss+1]=i..' still aboard' end end
if not game.forces.player.is_space_location_unlocked(nxt) then rcon.print(nxt..' is not discovered yet') return end
if #miss>0 then rcon.print("leg "..L.." at "..at.." waits: "..table.concat(miss," ")) return end
storage.leg=L+1 p.schedule={current=1,records={{station=nxt,wait_conditions={{type="inactivity",compare_type="and",ticks=60*36000}},allows_unloading=(nxt~="nauvis")}}} p.paused=false rcon.print("leg "..L.." done, off to "..nxt)
