-- BENCH ONLY: generate ground round 0,0 out to r cells and total an ore by patch.  r=600 ore=copper-ore
local s=game.surfaces.nauvis local r=tonumber(ARGS.kv.r) s.request_to_generate_chunks({0,0},math.ceil(r/32)) s.force_generate_chunk_requests()
local L={} for _,e in pairs(s.find_entities_filtered{type='resource',name=ARGS.kv.ore}) do local hit for _,p in pairs(L) do if math.abs(p.x-e.position.x)<45 and math.abs(p.y-e.position.y)<45 then hit=p break end end
 if not hit then hit={x=e.position.x,y=e.position.y,a=0,n=0,x0=1e9,x1=-1e9,y0=1e9,y1=-1e9} L[#L+1]=hit end hit.a=hit.a+e.amount hit.n=hit.n+1 hit.x0=math.min(hit.x0,e.position.x) hit.x1=math.max(hit.x1,e.position.x) hit.y0=math.min(hit.y0,e.position.y) hit.y1=math.max(hit.y1,e.position.y) end
for _,p in pairs(L) do rcon.print(string.format('%s %d,%d..%d,%d %dk %d',ARGS.kv.ore,p.x0,p.y0,p.x1,p.y1,p.a/1000,p.n)) end
