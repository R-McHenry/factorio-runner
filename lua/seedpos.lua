-- bench only: where the good things of one seed lie, as chunk clusters (R=8 chunks)
local seed=tonumber(ARGS.words[1]) local R=8
local g=game.surfaces.gleba.map_gen_settings g.seed=seed local s=game.create_surface("t"..seed,g)
for x=-R,R-1 do for y=-R,R-1 do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end s.force_generate_chunk_requests()
local A={{-256,-256},{256,256}} local o={"== seed "..seed}
local function cl(n,list,min) local z={} for _,p in pairs(list) do p=p.position local k=math.floor(p.x/64)..","..math.floor(p.y/64) z[k]=(z[k] or 0)+1 end
 local b={} for k,v in pairs(z) do if v>=min then b[#b+1]={k,v} end end table.sort(b,function(a,c) return a[2]>c[2] end) local t={} for i=1,math.min(9,#b) do t[i]="("..b[i][1].."):"..b[i][2] end o[#o+1]=n.." "..#list.." "..table.concat(t," ") end
cl("yum",s.find_tiles_filtered{name={"natural-yumako-soil"},area=A},40) cl("wyum",s.find_tiles_filtered{name={"wetland-yumako"},area=A},100)
cl("jel",s.find_tiles_filtered{name={"natural-jellynut-soil"},area=A},40) cl("wjel",s.find_tiles_filtered{name={"wetland-jellynut"},area=A},100)
for _,n in pairs{"iron-stromatolite","copper-stromatolite","stone"} do cl(n,s.find_entities_filtered{name=n,area=A},8) end
cl("nest",s.find_entities_filtered{type="unit-spawner",area=A},1)
game.delete_surface(s) rcon.print(table.concat(o,"\n"))
