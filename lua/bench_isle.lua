-- BENCH ONLY: the scrap island of our Fulgora tile by tile (x0 y0 x1 y1), and what stands on it and near
local s=game.surfaces.fulgora or game.planets.fulgora.create_surface() s.request_to_generate_chunks({-48,-104},6) s.force_generate_chunk_requests()
local a={} for i=1,4 do a[i]=tonumber(ARGS.words[i]) end
for y=a[2],a[4] do local r={} for x=a[1],a[3] do local t=s.get_tile(x,y).name local c=t:find("deep") and "~" or t:find("ocean") and "-" or "." if s.count_entities_filtered{name="scrap",area={{x,y},{x+1,y+1}}}>0 then c="S" end local e=s.find_entities_filtered{area={{x+.1,y+.1},{x+.9,y+.9}}} for _,q in pairs(e) do if q.type~="resource" and q.type~="decorative" then c=q.name:find("vault") and "V" or q.type=="cliff" and "c" or q.type=="simple-entity" and "r" or "?" end end r[#r+1]=c end rcon.print(string.format("%5d ",y)..table.concat(r)) end
for _,e in pairs(s.find_entities_filtered{name="fulgoran-ruin-vault",area={{-220,-220},{160,60}}}) do rcon.print("vault "..e.position.x..","..e.position.y) end
local n={} for _,e in pairs(s.find_entities_filtered{area={{a[1],a[2]},{a[3],a[4]}}}) do n[e.name]=(n[e.name] or 0)+1 end rcon.print(serpent.line(n,{comment=false}))
