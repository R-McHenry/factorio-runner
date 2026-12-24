-- follow a belt from X,Y down its stream; says where what it carries changes, and every end
local x,y=ARGS.words[1]:match('(-?%d+),(-?%d+)') local s=game.surfaces.nauvis
local st=s.find_entities_filtered{position={tonumber(x)+.5,tonumber(y)+.5},type={'transport-belt','underground-belt','splitter'}}[1]
if not st then rcon.print('no belt') return end
local seen,q,o={}, {{st,''}},{} local n=0
while #q>0 and n<3000 do local c=table.remove(q) local e,last=c[1],c[2] if not seen[e.unit_number] then seen[e.unit_number]=true n=n+1
 local t={} for i=1,e.get_max_transport_line_index() do for _,k in pairs(e.get_transport_line(i).get_contents()) do t[k.name]=(t[k.name] or 0)+k.count end end
 local k={} for a in pairs(t) do k[#k+1]=a end table.sort(k) local now=table.concat(k,'+')
 if now~=last then o[#o+1]=e.name:sub(1,3)..' '..math.floor(e.position.x)..','..math.floor(e.position.y)..' '..(now=='' and '(empty)' or now) end
 local outs=e.belt_neighbours.outputs if e.type=='underground-belt' and e.belt_to_ground_type=='input' then local p=e.underground_belt_neighbour if p then outs={p} end end
 if #outs==0 then o[#o+1]='END '..math.floor(e.position.x)..','..math.floor(e.position.y)..' '..now end
 for _,b in pairs(outs) do q[#q+1]={b,now} end end end
rcon.print(n..' pieces\n'..table.concat(o,'\n'))
