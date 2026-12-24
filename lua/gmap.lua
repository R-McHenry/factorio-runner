-- reads only: Gleba in letters: Y yumako trees J jellystems i/c stromatolites ! nests ~ deep water , wetland . firm ground (majority of a step)
local k=ARGS.kv local s=game.surfaces.gleba local X,Y,W,H,T=tonumber(k.x),tonumber(k.y),tonumber(k.w),tonumber(k.h),tonumber(k.step)
for j=0,H/T-1 do local l={} for i=0,W/T-1 do local x,y=X+i*T,Y+j*T local a={{x,y},{x+T,y+T}} local c
 local wet,deep=0,0 local q=math.max(1,math.floor(T/3)) local n=0 for u=0,T-1,q do for v=0,T-1,q do local t=s.get_tile(x+u,y+v) n=n+1 if t.name:find("deep") then deep=deep+1 elseif t.name:find("wetland") or t.name:find("wet") or t.collides_with("object") then wet=wet+1 end end end
 c=deep>n/2 and "~" or wet>n/2 and "," or "." 
 if s.count_entities_filtered{area=a,type={"unit-spawner","turret"},limit=1}>0 then c="!" else local y1,j1=s.count_entities_filtered{area=a,name="yumako-tree"},s.count_entities_filtered{area=a,name="jellystem"} if y1+j1>0 then c=y1>=j1 and "Y" or "J" elseif s.count_entities_filtered{area=a,name="iron-stromatolite"}>0 then c="i" elseif s.count_entities_filtered{area=a,name="copper-stromatolite"}>0 then c="c" end end
 l[#l+1]=c end rcon.print(string.format("%5d ",Y+j*T)..table.concat(l)) end
