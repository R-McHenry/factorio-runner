-- a loop from any of its belts: x= y= ; how many belts, and what each lane holds.
local s=game.surfaces.nauvis local x,y=tonumber(ARGS.kv.x),tonumber(ARGS.kv.y)
local b=s.find_entities_filtered{type="transport-belt",area={{x+0.1,y+0.1},{x+0.9,y+0.9}}}[1]
local seen,n,L={},0,{{},{}}
while b and not seen[b.unit_number] do seen[b.unit_number]=true n=n+1
 for l=1,2 do for _,c in pairs(b.get_transport_line(l).get_contents()) do L[l][c.name]=(L[l][c.name] or 0)+c.count end end
 local o=b.belt_neighbours.outputs[1]
 if not o and b.type=="underground-belt" and b.belt_to_ground_type=="input" then o=b.neighbours end
 b=o end
for l=1,2 do local t,q=0,{} for k,v in pairs(L[l]) do t=t+v q[#q+1]=k.."="..v end rcon.print("lane "..l.." of "..n.." belts, "..t.." of "..(n*4)..": "..table.concat(q," ")) end
