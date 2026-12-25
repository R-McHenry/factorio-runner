-- ore left (digit = hundreds of ore / 5 a tile, 9 = 4500 and more), with machines: ore= a=X0,Y0,X1,Y1 ; x = a dug-out drill, D a living one
local s=game.surfaces.nauvis local x0,y0,x1,y1=ARGS.kv.a:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)')
for y=y0,y1 do local r='' for x=x0,x1 do local c='.' local o=s.find_entities_filtered{name=ARGS.kv.ore,position={x+.5,y+.5}}[1] if o then c=tostring(math.min(9,math.floor(o.amount/500))) end
 local e=s.find_entities_filtered{area={{x+.1,y+.1},{x+.9,y+.9}},force='player',type={'mining-drill','transport-belt','electric-pole','roboport','underground-belt','pipe','logistic-container'}}[1]
 if e then c=({['mining-drill']='D',['transport-belt']='b',['underground-belt']='b',['electric-pole']='i',['roboport']='R'})[e.type] or '#' if e.type=='mining-drill' and e.status==defines.entity_status.no_minable_resources then c='x' end end r=r..c end rcon.print(string.format('%5d ',y)..r) end
