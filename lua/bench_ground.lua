-- BENCH ONLY: Vulcanus's ground, one letter a tile: x0 y0 x1 y1: ~ lava, ^ cliff, r rock, W tungsten ore
local s=game.surfaces.vulcanus or game.planets.vulcanus.create_surface() local a={} for i,v in pairs(ARGS.words) do a[i]=tonumber(v) end
s.request_to_generate_chunks({(a[1]+a[3])/2,(a[2]+a[4])/2},4) s.force_generate_chunk_requests()
for y=a[2],a[4] do local l={} for x=a[1],a[3] do local c="." if s.get_tile(x,y).name:find("lava") then c="~" else local p={{x+0.1,y+0.1},{x+0.9,y+0.9}} if s.count_entities_filtered{area=p,type="cliff"}>0 then c="^" elseif s.count_entities_filtered{area=p,type="simple-entity"}>0 then c="r" elseif s.count_entities_filtered{area=p,name="tungsten-ore"}>0 then c="W" end end l[#l+1]=c end rcon.print(string.format("%5d ",y)..table.concat(l)) end
