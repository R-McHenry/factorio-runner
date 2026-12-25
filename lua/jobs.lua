-- robots' orders by place (32-cell squares): ghosts, item requests and things ordered up; clear=X0,Y0,X1,Y1 takes back all in a box
local s,f=game.surfaces.nauvis,game.forces.player local c=ARGS.kv.clear local n=0
if c then local x0,y0,x1,y1=c:gsub('"',''):match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)') local a={{tonumber(x0),tonumber(y0)},{tonumber(x1),tonumber(y1)}}
 for _,e in pairs(s.find_entities_filtered{area=a,name={'entity-ghost','item-request-proxy'}}) do e.destroy() n=n+1 end
 for _,e in pairs(s.find_entities_filtered{area=a,to_be_deconstructed=true}) do e.cancel_deconstruction(f) n=n+1 end end
local g={} local function add(k,e) local q=math.floor(e.position.x/32)*32 ..','..math.floor(e.position.y/32)*32 ..' '..k g[q]=(g[q] or 0)+1 end
for _,e in pairs(s.find_entities_filtered{name='entity-ghost'}) do add('ghost',e) end for _,e in pairs(s.find_entities_filtered{name='item-request-proxy'}) do add('rounds',e) end for _,e in pairs(s.find_entities_filtered{to_be_deconstructed=true}) do add('up',e) end
local o={} for k,v in pairs(g) do o[#o+1]=k..'='..v end table.sort(o) rcon.print(n..' taken back; '..table.concat(o,'  ')) local h={} for _,e in pairs(s.find_entities_filtered{name='construction-robot'}) do h[#h+1]=math.floor(e.position.x)..','..math.floor(e.position.y) end rcon.print('robots out: '..table.concat(h,' '))
