-- BENCH ONLY: ores of our Vulcanus out to R chunks, by patch, and the demolishers
local s=game.surfaces.vulcanus or game.planets.vulcanus.create_surface() local R=tonumber(ARGS.words[1] or 12)
s.request_to_generate_chunks({0,0},R) s.force_generate_chunk_requests()
local a={} for _,e in pairs(s.find_entities_filtered{type="resource"}) do local k=e.name.." "..math.floor(e.position.x/64)*64 ..","..math.floor(e.position.y/64)*64 local q=a[k] or {n=0,a=0} q.n=q.n+1 q.a=q.a+e.amount a[k]=q end
local o={} for k,q in pairs(a) do if not k:find("geyser") and q.n>15 then o[#o+1]=k.." tiles "..q.n.." amount "..math.floor(q.a/1000).."k" end end table.sort(o) rcon.print(table.concat(o,"\n"))
for _,e in pairs(s.find_entities_filtered{type="segmented-unit"}) do rcon.print(e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y)) end
