-- places for a tap (inserter and provider chest) beside a belt that carries ITEM, in a box: ARGS ITEM X0,Y0,X1,Y1 [n=]; prints words for lua/ghost.lua. Powered ground only.
local s,f=game.surfaces.nauvis,game.forces.player local it=ARGS.words[1] local x0,y0,x1,y1=ARGS.words[2]:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)')
local poles=s.find_entities_filtered{type='electric-pole',force=f,area={{x0-10,y0-10},{x1+10,y1+10}}} local n=tonumber(ARGS.kv.n or 8) local o={}
local function pow(x,y) for _,p in pairs(poles) do local d=p.prototype.get_supply_area_distance() if math.abs(p.position.x-x)<=d and math.abs(p.position.y-y)<=d then return true end end end
local used={}
local function free(e,x,y) return not used[x..','..y] and s.can_place_entity{name=e,position={x,y},force=f} and s.count_entities_filtered{position={x,y},name='entity-ghost'}==0 end
for _,b in pairs(s.find_entities_filtered{type='transport-belt',force=f,area={{tonumber(x0),tonumber(y0)},{tonumber(x1),tonumber(y1)}}}) do
 local c=b.get_transport_line(1).get_item_count(it)+b.get_transport_line(2).get_item_count(it) if c>=4 and #o<n then
 for _,d in pairs{{1,0,12},{-1,0,4},{0,1,0},{0,-1,8}} do local x,y=b.position.x,b.position.y local ix,iy,cx,cy=x+d[1],y+d[2],x+2*d[1],y+2*d[2]
  if #o<n and free('inserter',ix,iy) and free('passive-provider-chest',cx,cy) and pow(ix,iy) and s.find_logistic_network_by_position({cx,cy},f) then used[ix..','..iy]=1 used[cx..','..cy]=1 o[#o+1]='inserter@'..ix..','..iy..'/'..d[3]..' passive-provider-chest@'..cx..','..cy break end end end end
rcon.print(table.concat(o,' '))
