-- the spider's robots take down the ruins (not the lightning attractors) and rocks in an area: a=X0,Y0,X1,Y1  (a planner's order, as with a deconstruction plan)
local s=game.surfaces.fulgora local x0,y0,x1,y1=ARGS.kv.a:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)') local n,left=0,0
for _,e in pairs(s.find_entities_filtered{area={{x0,y0},{x1,y1}}}) do if (e.name:find('ruin') and not e.name:find('attractor')) or e.name:find('rock') then left=left+1 if not e.to_be_deconstructed() and e.order_deconstruction('player') then n=n+1 end end end
rcon.print('ruins ordered out '..n..' of '..left..' still standing')
