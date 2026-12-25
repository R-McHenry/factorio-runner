-- follow a belt from X,Y against its stream to where it begins; coal, ore or whatever it carries is told by the way
local x,y=ARGS.words[1]:match('(-?%d+),(-?%d+)') local s=game.surfaces.nauvis
local st=s.find_entities_filtered{position={tonumber(x)+.5,tonumber(y)+.5},type={'transport-belt','underground-belt','splitter'}}[1] if not st then rcon.print('no belt') return end
local seen,q,o,n={}, {st},{},0
while #q>0 and n<3000 do local e=table.remove(q) if not seen[e.unit_number] then seen[e.unit_number]=true n=n+1
 local t={} for i=1,e.get_max_transport_line_index() do for _,k in pairs(e.get_transport_line(i).get_contents()) do t[k.name]=(t[k.name] or 0)+k.count end end local k={} for a,v in pairs(t) do k[#k+1]=a..v end
 local ins=e.belt_neighbours.inputs if e.type=='underground-belt' and e.belt_to_ground_type=='output' then ins={} local v=({[0]={0,1},[4]={-1,0},[8]={0,-1},[12]={1,0}})[e.direction] for k=1,9 do local u=s.find_entities_filtered{name=e.name,position={e.position.x+v[1]*k,e.position.y+v[2]*k}}[1] if u and u.direction==e.direction then if u.belt_to_ground_type=='input' then ins={u} end break end end end
 if #ins==0 then o[#o+1]='START '..e.name:sub(1,5)..' '..math.floor(e.position.x)..','..math.floor(e.position.y)..' d'..e.direction..' '..table.concat(k,'+') end
 for _,i in pairs(ins) do q[#q+1]=i end end end
rcon.print(n..' pieces; '..table.concat(o,' ; '))
