-- creep.lua X,Y N: laser creep. Finds the nest or worm of the cluster round X,Y that stands nearest to our lines, and orders N lasers 19 tiles short of it,
-- with a chain of poles from our nearest pole and roboports every 44 tiles; robots build it all. Said again when the first nests are dead, it goes on to the next.
local s=game.surfaces.nauvis local f=game.forces.player local w=ARGS.words local X,Y=w[1]:match("(-?%d+),(-?%d+)") X,Y=tonumber(X),tonumber(Y) local N=tonumber(w[2] or "10")
local function d(a,b) return math.sqrt((a.x-b.x)^2+(a.y-b.y)^2) end
local E=s.find_entities_filtered{force="enemy",type={"unit-spawner","turret"},position={X,Y},radius=tonumber(w[3] or "45")} if #E==0 then rcon.print("CLEAR") return end
local near={position={X,Y},radius=170}
local P=s.find_entities_filtered{type="electric-pole",force=f,position={X,Y},radius=220} local best,pole,foe=1e9
for _,p in pairs(P) do if p.electric_network_id==(ARGS.words[4] and tonumber(ARGS.words[4]) or p.electric_network_id) then local dc=math.sqrt((p.position.x-X)^2+(p.position.y-Y)^2) if dc<best then best=dc pole=p end end end
if not pole then rcon.print("no pole near") return end
best=1e9 for _,e in pairs(E) do local q=d(e.position,pole.position) if q<best then best=q foe=e end end
local a,b=pole.position,foe.position local L=d(a,b) local ux,uy=(b.x-a.x)/L,(b.y-a.y)/L
local used={} local function free(x,y,r) for _,u in pairs(used) do if math.abs(u[1]-x)<u[3]+r and math.abs(u[2]-y)<u[3]+r then return false end end return true end
local function put(name,x,y,r,reach) for k=0,reach do for i=-k,k do for j=-k,k do if math.max(math.abs(i),math.abs(j))==k then local px,py=x+i,y+j if free(px,py,r) and s.can_place_entity{name=name,position={px,py},force=f,build_check_type=defines.build_check_type.blueprint_ghost,forced=true} and s.count_entities_filtered{area={{px-r,py-r},{px+r,py+r}},force=f}==0 then
 local g=s.create_entity{name="entity-ghost",inner_name=name,position={px,py},force=f} if g then used[#used+1]={px,py,r} return {x=px,y=py} end end end end end end end
local goal=math.max(0,L-19) local n=0 local at=a
while true do local left=goal-((at.x-a.x)*ux+(at.y-a.y)*uy) if left<5 then break end local st=math.min(7.5,left) local q=put("medium-electric-pole",math.floor(at.x+ux*st)+.5,math.floor(at.y+uy*st)+.5,.5,2) if not q then q=put("medium-electric-pole",math.floor(at.x+ux*st*.7)+.5,math.floor(at.y+uy*st*.7)+.5,.5,4) end if not q then rcon.print("poles stop at "..at.x..","..at.y) break end at=q n=n+1 end
local gx,gy=at.x,at.y local ports=0
local function portd(x,y) local r=1e9 for _,p in pairs(s.find_entities_filtered{name="roboport",force=f}) do r=math.min(r,d(p.position,{x=x,y=y})) end for _,g in pairs(s.find_entities_filtered{ghost_name="roboport"}) do r=math.min(r,d(g.position,{x=x,y=y})) end return r end
-- ports: along the way, wherever none is within 42 tiles
for k=0,math.floor(goal/4) do local x,y=a.x+ux*k*4,a.y+uy*k*4 if portd(x,y)>40 then local q=put("roboport",math.floor(x),math.floor(y),2,6) if q then ports=ports+1 put("medium-electric-pole",q.x+2.5,q.y+.5,.5,2) end end end
local g=0 for i=1,N do local q=put("laser-turret",math.floor(gx),math.floor(gy),1,12) if q then g=g+1 if i%4==0 then put("medium-electric-pole",q.x+1.5,q.y+.5,.5,2) end end end
rcon.print(string.format("%d foes, nearest %s at %d,%d; poles %d ports %d lasers %d at %d,%d",#E,foe.name,b.x,b.y,n,ports,g,gx,gy))
