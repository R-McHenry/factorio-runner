-- reads only: nearest ruin vaults, scrap patches and islands around 0,0 on Fulgora. ARGS r=RADIUS gen=yes
local s=game.surfaces.fulgora or game.planets.fulgora.create_surface()
local r=tonumber(ARGS.kv.r or 300) if ARGS.kv.gen then s.request_to_generate_chunks({0,0},math.ceil(r/32)) s.force_generate_chunk_requests() end
local o={}
for _,e in pairs(s.find_entities_filtered{name={"fulgoran-ruin-vault","fulgoran-ruin-colossal"},area={{-r,-r},{r,r}}}) do o[#o+1]=e.name:sub(15).." "..math.floor(e.position.x)..","..math.floor(e.position.y) end
local g={} for _,e in pairs(s.find_entities_filtered{name="scrap",area={{-r,-r},{r,r}}}) do local k=math.floor(e.position.x/40)*40 ..","..math.floor(e.position.y/40)*40 g[k]=g[k] or {0,0} g[k][1]=g[k][1]+1 g[k][2]=g[k][2]+e.amount end
for k,v in pairs(g) do if v[1]>150 then o[#o+1]="scrap "..k.." "..v[1].." cells "..math.floor(v[2]/1000).."k" end end
rcon.print(table.concat(o,"\n"))
