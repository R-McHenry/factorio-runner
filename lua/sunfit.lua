-- panels wherever one fits beside a pole that stands: ARGS n= x0= y0= x1= y1=
local k=ARGS.kv local s,f=game.surfaces.nauvis,game.forces.player local n=0
for _,p in pairs(s.find_entities_filtered{type='electric-pole',force=f,area={{k.x0,k.y0},{k.x1,k.y1}}}) do if p.name=='small-electric-pole' or p.name=='medium-electric-pole' then local r=p.name=='small-electric-pole' and 3 or 4
 for dx=-r,r do for dy=-r,r do if n<tonumber(k.n) and (math.abs(dx)>1 or math.abs(dy)>1) then local q={p.position.x+dx,p.position.y+dy}
  if s.count_entities_filtered{area={{q[1]-1.4,q[2]-1.4},{q[1]+1.4,q[2]+1.4}}}==0 and s.can_place_entity{name='solar-panel',position=q,force=f,build_check_type=defines.build_check_type.manual} then if s.create_entity{name='entity-ghost',inner_name='solar-panel',position=q,force=f} then n=n+1 end end end end end end end
rcon.print(n..' panels asked')
