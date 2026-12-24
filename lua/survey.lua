-- a planet's ground round 0,0. ARGS: PLANET R STEP. '#' no building (deep), 'o' partly, '.' ground, 'S' scrap or the ore named
local p=game.planets[ARGS.words[1]] local s=p.surface or p.create_surface() local R,st=tonumber(ARGS.words[2]),tonumber(ARGS.words[3])
s.request_to_generate_chunks({0,0},math.ceil(R/32)+1) s.force_generate_chunk_requests()
for y=-R,R-1,st do local r={} for x=-R,R-1,st do local n,k=0,0 for a=0,st-1,2 do for b=0,st-1,2 do k=k+1 local t=s.get_tile(x+a,y+b) if t.collides_with('object') and t.collides_with('water_tile') or t.name:find('deep') then n=n+1 end end end
 local o=s.count_entities_filtered{type='resource',area={{x,y},{x+st,y+st}}} r[#r+1]=o>st and 'S' or n==0 and '.' or n==k and '#' or 'o' end rcon.print(string.format('%5d ',y)..table.concat(r)) end
