-- BENCH ONLY: ores of our Vulcanus out to R chunks, by patch, and the demolishers
local s=game.surfaces.vulcanus or game.planets.vulcanus.create_surface() local R=tonumber(ARGS.words[1] or 12)
s.request_to_generate_chunks({0,0},R) s.force_generate_chunk_requests()
local a={} for _,e in pairs(s.find_entities_filtered{type="resource"}) do local k=e.name.." "..math.floor(e.position.x/64)*64 ..","..math.floor(e.position.y/64)*64 local q=a[k] or {n=0,a=0} q.n=q.n+1 q.a=q.a+e.amount a[k]=q end
local o={} for k,q in pairs(a) do if not k:find("geyser") and q.n>15 then o[#o+1]=k.." tiles "..q.n.." amount "..math.floor(q.a/1000).."k" end end table.sort(o) rcon.print(table.concat(o,"\n"))
for _,e in pairs(s.find_entities_filtered{type="segmented-unit"}) do rcon.print(e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y)) end
-- whose land each tungsten chunk is
local c={} for _,o in pairs(s.find_entities_filtered{name="tungsten-ore"}) do local x,y=math.floor(o.position.x/32),math.floor(o.position.y/32) local k=x..","..y c[k]=c[k] or {n=0,t=s.get_territory_for_chunk({x,y}),x0=1e9,x1=-1e9,y0=1e9,y1=-1e9} local q=c[k] q.n=q.n+o.amount q.x0=math.min(q.x0,o.position.x) q.x1=math.max(q.x1,o.position.x) q.y0=math.min(q.y0,o.position.y) q.y1=math.max(q.y1,o.position.y) end
for k,v in pairs(c) do local u=v.t and v.t.get_segmented_units()[1] rcon.print("W chunk "..k.." "..v.n.." box "..math.floor(v.x0)..","..math.floor(v.y0).." "..math.floor(v.x1)..","..math.floor(v.y1).." "..(v.t and ("held by "..(u and u.prototype.name or "nobody")) or "FREE")) end
