-- what the ground round the start holds: generates (and charts) R chunks round 0,0
local s=game.surfaces.gleba local R=tonumber(ARGS.words[1] or 6)
for x=-R,R-1 do for y=-R,R-1 do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end
s.force_generate_chunk_requests()
local a={{-R*32,-R*32},{R*32,R*32}}
local o={}
for _,n in pairs{"iron-stromatolite","copper-stromatolite","stone","yumako-tree","jellystem","gleba-spawner","gleba-spawner-small"} do
 local z={} local c=0 local b={}
 for _,e in pairs(s.find_entities_filtered{name=n,area=a}) do c=c+1
  local k=math.floor(e.position.x/32)..","..math.floor(e.position.y/32) z[k]=(z[k] or 0)+1 end
 for k,v in pairs(z) do b[#b+1]=k..":"..v end table.sort(b)
 o[#o+1]=n.." "..c.." | "..table.concat(b," ") end
local t={} for _,n in pairs{"natural-yumako-soil","natural-jellynut-soil","wetland-yumako","wetland-jellynut","gleba-deep-lake"} do t[#t+1]=n.."="..s.count_tiles_filtered{name=n,area=a} end
o[#o+1]=table.concat(t," ")
rcon.print(table.concat(o,"\n"))
