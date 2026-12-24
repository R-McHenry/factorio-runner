-- what stands in a box and what each machine says of itself.  box.lua box=X0,Y0,X1,Y1
local a,b,c,d=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local o,N={},{} for k,v in pairs(defines.entity_status) do N[v]=k end
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{tonumber(a),tonumber(b)},{tonumber(c)+1,tonumber(d)+1}},force="player"}) do local t=e.type
 if t~="transport-belt" and t~="electric-pole" and t~="logistic-robot" and t~="construction-robot" then
 local inv={} for i=1,6 do local v=e.get_inventory(i) if v then for _,x in pairs(v.get_contents()) do inv[#inv+1]=x.name.."="..x.count end end end
 o[#o+1]=(t=="entity-ghost" and "GHOST "..e.ghost_name or e.name).." "..math.floor(e.position.x)..","..math.floor(e.position.y).." "..(e.status and N[e.status] or "").." "..table.concat(inv," ") end end
rcon.print(table.concat(o,"\n"))
