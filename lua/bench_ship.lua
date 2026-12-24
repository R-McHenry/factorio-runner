-- BENCH ONLY: the raft with its sails, free. ARGS: make | fill | go
local F=game.forces.player
if ARGS.words[1]=="make" then F.research_all_technologies()
 for _,t in pairs(F.technologies) do if t.name:find("projectile") or t.name:find("weapon%-shooting") then local n=tonumber(t.name:match("(%d+)$")) if n>2 then t.researched=false if t.level>n then t.level=n end end end end
 local p=F.create_space_platform{name="raft",planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack() rcon.print(p.surface.name.." damage "..F.get_ammo_damage_modifier("bullet")) return end
local p for _,q in pairs(F.platforms) do p=q end
if ARGS.words[1]=="fill" then local o={}
 for n,c in pairs{["space-platform-foundation"]=640,["asteroid-collector"]=3,crusher=3,["solar-panel"]=16,["electric-furnace"]=1,["assembling-machine-2"]=3,inserter=35,["fast-inserter"]=2,["medium-electric-pole"]=22,["chemical-plant"]=3,thruster=2,["gun-turret"]=12,pipe=40,["pipe-to-ground"]=20,["transport-belt"]=80,["underground-belt"]=4} do local k=p.hub.insert{name=n,count=c} if k<c then o[#o+1]=n.." only "..k end end rcon.print("filled "..table.concat(o,", ")) end
if ARGS.words[1]=="rounds" then local n=tonumber(ARGS.kv.n) local k=p.hub.insert{name="firearm-magazine",count=n} rcon.print("rounds "..k) end
if ARGS.words[1]=="one" then for _,e in pairs(p.surface.find_entities_filtered{name="thruster"}) do if e.position.x>0 then e.destroy() end end rcon.print("one engine") end
