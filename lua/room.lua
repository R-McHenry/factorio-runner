-- free 3x3 places for solar panels near the poles' reach north of the field
local s=game.surfaces.gleba local P={} for y=-60,-2 do for x=88,136 do if s.can_place_entity{name='solar-panel',position={x+.5,y+.5},force='player',build_check_type=defines.build_check_type.manual} then P[#P+1]=x..','..y end end end rcon.print(#P..' '..table.concat(P,' '):sub(1,700))
