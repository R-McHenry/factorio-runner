-- free ground 14 wide 3 high within the port's reach
local s=game.surfaces.gleba local P={} for x=88,118 do for y=-27,20 do local ok=true for i=0,13 do for j=-1,3 do if ok and not s.can_place_entity{name='small-electric-pole',position={x+i+.5,y+j+.5},force='player',build_check_type=defines.build_check_type.manual} then ok=false end end if not ok then break end end if ok then P[#P+1]={x,y} end end end
rcon.print(#P..' '..serpent.line(P):sub(1,500))
