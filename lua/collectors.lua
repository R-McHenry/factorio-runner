-- Collectors on a platform, as ghosts, with floor ghosts under their two back rows only (their front row and three cells beyond must be
-- open space, and the toolkit's paste lays floor under all nine cells). ARGS on=PLATFORM X,Y,DIR[,CHUNK...] ...   DIR N E S W
local kv,F=ARGS.kv,game.forces.player local p for _,q in pairs(F.platforms) do if q.name==kv.on then p=q end end
if not p or not p.surface then rcon.print("no platform "..tostring(kv.on)) return end
local s,D=p.surface,{N=0,E=4,S=8,W=12} local n,t=0,0
for _,w in ipairs(ARGS.words) do local a={} for v in w:gmatch("[^,]+") do a[#a+1]=v end local x,y,d=tonumber(a[1]),tonumber(a[2]),a[3]
 for i=-1,1 do for j=0,1 do local cx,cy=x+i,y+j if d=="S" then cx,cy=x+i,y-j elseif d=="E" then cx,cy=x-j,y+i elseif d=="W" then cx,cy=x+j,y+i end
  if s.get_tile(cx,cy).name=="empty-space" and s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position={cx+.5,cy+.5},force=F} then t=t+1 end end end
 local e=s.create_entity{name="entity-ghost",inner_name="asteroid-collector",position={x+.5,y+.5},direction=D[d],force=F}
 if e then n=n+1 for i=4,#a do e.set_filter(i-3,a[i]) end end end
rcon.print(n.." collector ghosts, "..t.." floor ghosts")
