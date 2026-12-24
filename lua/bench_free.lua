-- BENCH ONLY: a fresh platform with everything free. ARGS name=N  -> prints its surface; a second call with fill=1 fills the hub.
local F=game.forces.player
local kv=ARGS.kv
if not kv.fill then for _,p in pairs(F.platforms) do p.destroy(0) end
 local p=F.create_space_platform{name=kv.name or "bench",planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack()
 F.research_all_technologies() for _,r in pairs{"advanced-asteroid-processing"} do F.technologies[r].researched=true end
 rcon.print(p.surface.name)
else for _,p in pairs(F.platforms) do local t={} for w,n in pairs(kv) do if prototypes.item[w] then t[#t+1]=w.."="..p.hub.insert{name=w,count=tonumber(n)} end end rcon.print(table.concat(t," ")) end end
