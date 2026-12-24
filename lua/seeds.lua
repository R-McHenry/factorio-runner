-- bench only: Gleba surfaces of other seeds, how near the start each good thing lies
local a,b=tonumber(ARGS.words[1]),tonumber(ARGS.words[2]) local R=6
local g=game.surfaces.gleba.map_gen_settings local o={}
if a==0 then o[1]="gleba seed "..g.seed.." nauvis "..game.surfaces.nauvis.map_gen_settings.seed end
for seed=a,b do g.seed=seed local s=game.create_surface("t"..seed,g)
 for x=-R,R-1 do for y=-R,R-1 do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end s.force_generate_chunk_requests()
 local l={"s"..seed} local A={{-192,-192},{192,192}}
 local function near(list,n) local d={} for _,p in pairs(list) do p=p.position d[#d+1]=math.floor(math.max(math.abs(p.x),math.abs(p.y))) end table.sort(d) return #d..(d[n] and ("@"..d[n]) or "") end
 for _,n in pairs{"natural-yumako-soil","natural-jellynut-soil","wetland-yumako","wetland-jellynut"} do l[#l+1]=n:sub(1,11).." "..near(s.find_tiles_filtered{name=n,area=A},150) end
 for _,n in pairs{"yumako-tree","jellystem","iron-stromatolite","copper-stromatolite","stone"} do l[#l+1]=n:sub(1,9).." "..near(s.find_entities_filtered{name=n,area=A},20) end
 l[#l+1]="nests "..near(s.find_entities_filtered{type="unit-spawner",area=A},1)
 local w=s.count_tiles_filtered{area={{-60,-60},{60,60}},collision_mask="water_tile"} l[#l+1]="wet60 "..w
 o[#o+1]=table.concat(l," | ") game.delete_surface(s) end
rcon.print(table.concat(o,"\n"))
