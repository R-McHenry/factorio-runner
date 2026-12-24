-- what the ground round home holds: a line per y, '#' taken (pieces, rocks left out), '~' no ground, '.' free, 'T' turret. ARGS x0 y0 x1 y1
local s=game.surfaces[ARGS.kv.on or 'nauvis'] local x0,y0,x1,y1=table.unpack(ARGS.words) x0,y0,x1,y1=tonumber(x0),tonumber(y0),tonumber(x1),tonumber(y1)
local G={} for _,e in pairs(s.find_entities_filtered{area={{x0,y0},{x1+1,y1+1}},force='player'}) do if e.type~='spider-vehicle' and e.type~='spider-leg' and e.type~='construction-robot' and e.type~='logistic-robot' and e.type~='item-request-proxy' then local b=e.bounding_box
 local c=(e.type=='ammo-turret' or (e.type=='entity-ghost' and e.ghost_type=='ammo-turret')) and 'T' or ((e.type=='mining-drill' or e.type=='roboport' or e.type=='pumpjack') and 'M' or '#')
 for x=math.floor(b.left_top.x+.01),math.ceil(b.right_bottom.x-.01)-1 do for y=math.floor(b.left_top.y+.01),math.ceil(b.right_bottom.y-.01)-1 do G[x..','..y]=c end end end end
for y=y0,y1 do local r={} for x=x0,x1 do local c=G[x..','..y] if not c then local t=s.get_tile(x,y) c=(t.valid and t.collides_with('player')) and '~' or '.' end r[#r+1]=c end rcon.print(table.concat(r)) end
