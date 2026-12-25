-- the little works on Gleba as ghosts round a point where the ground takes them: x= y=
local s=game.surfaces.gleba local X,Y=tonumber(ARGS.kv.x),tonumber(ARGS.kv.y)
local function free(n,x,y) return s.can_place_entity{name=n,position={x,y},force='player',build_check_type=defines.build_check_type.manual} and s.count_entities_filtered{type='entity-ghost',area={{x-1.4,y-1.4},{x+1.4,y+1.4}}}==0 end
for R=0,8 do for dx=-R,R do for dy=-R,R do local x,y=X+dx,Y+dy local ok=true
 local L={} L[#L+1]={'assembling-machine-2',x+.5,y+.5} L[#L+1]={'medium-electric-pole',x+2.5,y+.5} for i=0,4 do L[#L+1]={'solar-panel',x+4.5+3*(i%2)-(i%2==0 and 0 or 0),y-2.5+3*math.floor(i/2)} end
 for _,q in pairs(L) do if not free(q[1],q[2],q[3]) then ok=false end end
 if ok then for _,q in pairs(L) do s.create_entity{name='entity-ghost',inner_name=q[1],position={q[2],q[3]},force='player',recipe=q[1]=='assembling-machine-2' and 'nutrients-from-spoilage' or nil} end rcon.print('placed at '..x..','..y) return end end end end rcon.print('no room')
