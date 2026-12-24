-- BENCH ONLY: makes Vulcanus's ground round the landing place and says where things lie
local s=game.surfaces.vulcanus or game.planets.vulcanus.create_surface() local r=tonumber(ARGS.words[1] or 5)
for x=-r,r do for y=-r,r do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end s.force_generate_chunk_requests()
local g={} for _,e in pairs(s.find_entities_filtered{type="resource"}) do local k=e.name local b=math.floor(e.position.x/32)..","..math.floor(e.position.y/32) g[k]=g[k] or {} g[k][b]=(g[k][b] or 0)+e.amount end
for k,v in pairs(g) do local l={} for b,n in pairs(v) do l[#l+1]=b.."="..math.floor(n) end table.sort(l) rcon.print(k..": "..table.concat(l," ")) end
local c={} for _,e in pairs(s.find_entities_filtered{name={"huge-volcanic-rock","big-volcanic-rock","big-volcanic-rock-hot","huge-volcanic-rock-hot"}}) do local b=math.floor(e.position.x/32)..","..math.floor(e.position.y/32) c[b]=(c[b] or 0)+(e.name:find("huge") and 9 or 5) end
local l={} for b,n in pairs(c) do l[#l+1]=b.."="..n end table.sort(l) rcon.print("tungsten in rocks by chunk: "..table.concat(l," "))
for _,e in pairs(s.find_entities_filtered{type="segmented-unit"}) do rcon.print("worm "..e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y)) end
local t={} for y=-r*32,r*32+31,8 do local w="" for x=-r*32,r*32+31,4 do local n=s.get_tile(x,y).name w=w..(n:find("lava") and "~" or (s.count_entities_filtered{type="cliff",area={{x,y},{x+4,y+8}}}>0 and "^" or ".")) end t[#t+1]=string.format("%5d %s",y,w) end rcon.print(table.concat(t,"\n"))
