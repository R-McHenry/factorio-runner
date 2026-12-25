-- thicken.lua X,Y R N: up to N laser ghosts on free ground within R of X,Y, every one under a standing pole; the nearest first
local w=ARGS.words local x,y=w[1]:match("(-?%d+),(-?%d+)") x,y=tonumber(x),tonumber(y) local R,N=tonumber(w[2]),tonumber(w[3]) local s=game.surfaces.nauvis local f=game.forces.player
local reach={["medium-electric-pole"]=3.5,["small-electric-pole"]=2.5,substation=9} local P={} local n=0 local put={}
local C={} for _,p in pairs(s.find_entities_filtered{type="electric-pole",force=f,area={{x-R,y-R},{x+R,y+R}}}) do local r=reach[p.name] or 0 for dx=-math.floor(r),math.floor(r)+1 do for dy=-math.floor(r),math.floor(r)+1 do local c={math.floor(p.position.x)+dx,math.floor(p.position.y)+dy} C[#C+1]={(c[1]-x)^2+(c[2]-y)^2,c} end end end
table.sort(C,function(a,b) return a[1]<b[1] end)
for _,c in ipairs(C) do if n>=N then break end local q=c[2]
 if s.can_place_entity{name="laser-turret",position=q,force=f,build_check_type=defines.build_check_type.manual_ghost} and s.count_entities_filtered{area={{q[1]-1.4,q[2]-1.4},{q[1]+1.4,q[2]+1.4}},type={"unit","resource","corpse","tree","construction-robot","logistic-robot","simple-entity","item-entity"},invert=true}==0 then
  s.create_entity{name="entity-ghost",inner_name="laser-turret",position=q,force=f,expires=false} n=n+1 put[#put+1]=q[1]..","..q[2] end end
rcon.print("lasers asked "..n..": "..table.concat(put," "))
