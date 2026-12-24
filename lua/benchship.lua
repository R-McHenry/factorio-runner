-- bench only: a free platform with what it asks for in the hub. ARGS name=N planet=P | fill ITEM=N ... | go to=P[,P]
local kv,F=ARGS.kv,game.forces.player local w=ARGS.words[1]
if w=="make" then for _,p in pairs(F.platforms) do p.destroy(1) end
 for _,t in pairs(F.technologies) do t.researched=false end
 for _,n in ipairs(ARGS.words) do if F.technologies[n] then F.technologies[n].researched=true end end
 F.unlock_space_platforms() local p=F.create_space_platform{name=kv.name,planet=kv.planet or "nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack() rcon.print(p.surface.name.." tiles "..p.surface.count_tiles_filtered{name="space-platform-foundation"}) return end
local p for _,q in pairs(F.platforms) do p=q end
if w=="fill" then for n,v in pairs(kv) do p.hub.insert{name=n,count=tonumber(v)} end rcon.print("ok") return end
if w=="go" then local r={} for d in kv.to:gmatch("[^,]+") do pcall(function() F.unlock_space_location(d) end) r[#r+1]={station=d,wait_conditions={{type="time",compare_type="and",ticks=7200}}} end p.schedule={current=1,records=r} p.paused=false rcon.print("away") return end
local h={} for _,c in pairs(p.hub.get_inventory(defines.inventory.hub_main).get_contents()) do h[#h+1]=c.name.."="..c.count end
local s=p.surface local g,d,st={},{},{} for _,e in pairs(s.find_entities_filtered{type="entity-ghost"}) do g[e.ghost_name]=(g[e.ghost_name] or 0)+1 end
local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
for _,e in pairs(s.find_entities_filtered{force="player"}) do if e.type~="entity-ghost" and e.type~="tile-ghost" and e.status and e.type~="inserter" and e.type~="solar-panel" and e.type~="electric-pole" then local k=e.name.." "..N[e.status] st[k]=(st[k] or 0)+1 end end
rcon.print(string.format("%.2fh at %s dist %s speed %.0f hub hp %.0f tiles %d ghosts %s tileghosts %d\nhub %s\n%s",game.tick/216000,p.space_location and p.space_location.name or "-",p.space_connection and p.space_connection.name.." "..math.floor(p.distance*100).."%" or "-",p.speed*60,p.hub.health,s.count_tiles_filtered{name="space-platform-foundation"},serpent.line(g),s.count_entities_filtered{type="tile-ghost"},table.concat(h," "),serpent.line(st)))
