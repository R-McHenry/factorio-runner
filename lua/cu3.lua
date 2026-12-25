-- The copper field's last thick corner: up to eight drills on a belt along y=38, up x=-30 into the old belt at y=31. Drills are those that stand on spent ground.   cu3.lua a=1
local s=game.surfaces.nauvis local F="player" local d=defines.direction local M=defines.build_check_type.manual_ghost
for _,e in pairs(s.find_entities_filtered{force=F,area={{-47,35},{-29.5,39}}}) do if e.type~="entity-ghost" and e.type~="construction-robot" and e.type~="logistic-robot" and e.name~="electric-mining-drill" then e.order_deconstruction(F) end end
local function g(n,x,y,k) local e=s.create_entity{name="entity-ghost",inner_name=n,position={x,y},direction=k,force=F} return e and 1 or 0 end
local b,dr=0,0 for x=-46.5,-31.5 do b=b+g("transport-belt",x,38.5,d.east) end for y=38.5,32.5,-1 do b=b+g("transport-belt",-30.5,y,d.north) end
for _,x in pairs{-44.5,-41.5,-37.5,-34.5} do dr=dr+g("electric-mining-drill",x,36.5,d.south) end for _,x in pairs{-39.5,-32.5} do g("medium-electric-pole",x,36.5) end
for _,x in pairs{-44.5,-41.5,-38.5,-35.5,-32.5} do if s.can_place_entity{name="electric-mining-drill",position={x,40.5},direction=d.north,force=F,build_check_type=M} then local n=0 for _,q in pairs(s.find_entities_filtered{type="resource",name="copper-ore",area={{x-2.5,38},{x+2.5,43}}}) do n=n+q.amount end if n>600 then dr=dr+g("electric-mining-drill",x,40.5,d.north) end end end
rcon.print("CU3 belts "..b.." drills "..dr)
