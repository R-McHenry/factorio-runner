-- the asking chests of an area switched on or off, as the tick box on a request section does: a=X0,Y0,X1,Y1 on=yes|no [surface=]
local s=game.surfaces[ARGS.kv.surface or 'nauvis'] local x0,y0,x1,y1=ARGS.kv.a:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)') local n=0
for _,e in pairs(s.find_entities_filtered{name='requester-chest',area={{x0,y0},{x1,y1}},force='player'}) do local p=e.get_logistic_point(defines.logistic_member_index.logistic_container) for _,x in pairs(p.sections) do x.active=ARGS.kv.on=='yes' end n=n+1 end rcon.print(n..' chests asking: '..ARGS.kv.on)
