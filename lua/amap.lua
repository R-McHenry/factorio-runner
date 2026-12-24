-- reads only: a letter map. ARGS on=SURFACE x= y= w= h= step=  (~ = liquid/deep, . = land, s = ore/scrap, # = thing in the way, o = cliff)
local k=ARGS.kv local s=game.surfaces[k.on] local X,Y,W,H,T=tonumber(k.x),tonumber(k.y),tonumber(k.w),tonumber(k.h),tonumber(k.step or 4) local o={}
for j=0,H/T-1 do local l={} for i=0,W/T-1 do local x,y=X+i*T,Y+j*T local c="." 
 local a={{x,y},{x+T,y+T}} local t=s.get_tile(x+math.floor(T/2),y+math.floor(T/2)) if t.collides_with("player") or t.name:find("deep") then c="~" elseif t.name:find("shallow") then c="," end
 local n=0 for _,e in pairs(s.find_entities_filtered{area=a}) do if e.type=="resource" then c=e.name=="scrap" and "s" or e.name:sub(1,1) elseif e.type=="cliff" then c="o" elseif e.type=="simple-entity" and c=="." then c=e.name:find("vault") and "V" or "#" elseif e.type=="unit-spawner" or e.type=="turret" then c="!" end end
 l[#l+1]=c end o[#o+1]=string.format("%5d ",Y+j*T)..table.concat(l) end
rcon.print(table.concat(o,"\n"))
