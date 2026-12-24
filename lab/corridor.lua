local s=game.surfaces.nauvis local o={}
local function chk(n,x0,y0,x1,y1) local a={{x0,y0},{x1,y1}} local c=s.find_entities_filtered{area=a,type="cliff"} local t={} for i=1,math.min(#c,6) do t[#t+1]=math.floor(c[i].position.x)..","..math.floor(c[i].position.y) end o[#o+1]=n.." cliffs "..#c.." "..table.concat(t," ").." water "..s.count_tiles_filtered{area=a,collision_mask="water_tile"}.." trees "..s.count_entities_filtered{area=a,type="tree"} end
chk("diag",305,18,345,48) chk("main y38-48 x335-500",335,36,500,50) chk("north x496-510",494,-215,512,50) chk("block2",246,5,308,62) chk("eastern works",505,-175,570,-35)
for _,e in pairs(s.find_entities_filtered{area={{400,-290},{640,80}},type={"unit-spawner","turret"},force="enemy"}) do o[#o+1]=e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y) end
local c=s.find_entities_filtered{area={{330,0},{470,70}},type="cliff"} local t={} for _,e in pairs(c) do t[#t+1]=math.floor(e.position.x)..","..math.floor(e.position.y) end o[#o+1]=table.concat(t," ")
rcon.print(table.concat(o,"\n"))
