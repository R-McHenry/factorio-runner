-- necoal.lua: the north-eastern coal field (375..408,-165..-130) as ghosts: drills into provider chests, a chain of poles and roboports from the nearest grid pole, lasers round it. Robots carry the coal.
local s=game.surfaces.nauvis local f=game.forces.player local mg=defines.build_check_type.manual_ghost local n={}
local function ghost(name,x,y,d) local p=s.can_place_entity{name=name,position={x,y},direction=d,force=f,build_check_type=mg} if not p then return false end s.create_entity{name="entity-ghost",inner_name=name,position={x,y},direction=d,force=f,expires=false} n[name]=(n[name] or 0)+1 return true end
local function near(name,x,y,r) local p=s.find_non_colliding_position(name,{x,y},r,1,true) if p then return p.x,p.y end end
local Y=-138 local X0=377
for i=0,7 do local x=X0+3*i if ghost("passive-provider-chest",x+.5,Y+.5) then ghost("electric-mining-drill",x+.5,Y-1.5,defines.direction.south) ghost("electric-mining-drill",x+.5,Y+2.5,defines.direction.north) if i%2==0 then ghost("medium-electric-pole",x+1.5+.0,Y+.5) end end end
local best for _,p in pairs(s.find_entities_filtered{type="electric-pole",force=f,area={{270,-120},{345,-40}}}) do local d=(p.position.x-X0)^2+(p.position.y-Y)^2 if not best or d<best[1] then best={d,p.position.x,p.position.y} end end
local ax,ay=best[2],best[3] local dx,dy=X0+1.5-ax,Y+.5-ay local L=(dx^2+dy^2)^.5 local k=math.ceil(L/7.3) for i=1,k-1 do local x,y=near("medium-electric-pole",ax+dx*i/k,ay+dy*i/k,1.2) if x then ghost("medium-electric-pole",x,y) else rcon.print("no pole at "..i) end end
rcon.print("from "..ax..","..ay.." "..L)
local m=math.ceil(L/30) for i=1,m do local px,py=ax+dx*i/m*.97,ay+dy*i/m*.97 local x,y=near("roboport",px+4,py+(i==m and 9 or 3),5) if x then ghost("roboport",x,y) rcon.print("port "..x..","..y) local qx,qy=near("medium-electric-pole",x-3,y-1,1.5) if qx then ghost("medium-electric-pole",qx,qy) end end end
for _,p in pairs{{374,-143},{374,-133},{386,-143.5},{398,-143},{402,-139},{402,-134},{402,-143},{390,-132}} do local x,y=near("laser-turret",p[1],p[2],3) if x and ghost("laser-turret",x,y) then local qx,qy=near("medium-electric-pole",x+2,y,1) if qx then ghost("medium-electric-pole",qx,qy) end end end
rcon.print(serpent.line(n))
