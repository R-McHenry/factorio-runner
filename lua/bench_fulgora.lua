-- BENCH ONLY: our own Fulgora: each cell STEP tiles, ~ oil sea, . land, S scrap; R chunks out, then the scrap patches and the landing spot
local s=game.surfaces.fulgora or game.planets.fulgora.create_surface() local R,Z=tonumber(ARGS.words[1] or 8),tonumber(ARGS.words[2] or 8)
s.request_to_generate_chunks({0,0},R) s.force_generate_chunk_requests()
local m={} for y=-R*32,R*32-1,Z do local r={} for x=-R*32,R*32-1,Z do local t=s.get_tile(x+Z/2,y+Z/2).name local c=t:find("deep") and "~" or t:find("ocean") and "-" or "." if s.count_entities_filtered{name="scrap",area={{x,y},{x+Z,y+Z}}}>Z*Z/4 then c="S" end r[#r+1]=c end m[#m+1]=string.format("%5d ",y)..table.concat(r) end rcon.print(table.concat(m,"\n"))
local a={} for _,e in pairs(s.find_entities_filtered{type="resource"}) do local k=e.name.." "..math.floor(e.position.x/32)*32 ..","..math.floor(e.position.y/32)*32 local q=a[k] or {n=0,a=0} q.n=q.n+1 q.a=q.a+e.amount a[k]=q end
local o={} for k,q in pairs(a) do o[#o+1]=k.." tiles "..q.n.." amount "..math.floor(q.a/1000).."k" end table.sort(o) rcon.print(table.concat(o,"\n"))
rcon.print("spawn "..serpent.line(game.forces.player.get_spawn_position(s)))
